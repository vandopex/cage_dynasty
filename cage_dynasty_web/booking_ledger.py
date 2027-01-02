"""BookingLedger — S1 LEDGER-AI-WRITES.

One doorway in front of the two AI booking stores. Every add, removal and
whole-card op routed through here records a journal entry with
(seq, week, fight_id, fighter ids, store, reason, caller site). Journal
lives in memory only and is not saved (D4). Behavior: identical to the
pre-ledger code; each method performs exactly the list operation the site
performs today, in the same order, and does not re-decide anything.

R1: in _top_up_pipeline, hand_off() and drop_from_queue() journal ONLY;
    neither touches the queue list. apply_drain(_drained_ids) performs
    the one filter removal, exactly as the pre-ledger line did.
R2: journal capped at 5000 entries (oldest dropped). journal_counts()
    returns separate cumulative counters that are never trimmed.
R3: set_card() journals REPLACED_LOST for any fight_id on the old card
    that is absent from the new card. Journal only; no behavior change.
"""
from __future__ import annotations
import sys
from collections import Counter


class BookingLedger:
    JOURNAL_CAP = 5000

    def __init__(self, bridge, on_change=None):
        self._bridge = bridge
        # MAIN-EVENT1 F1: callback invoked after every change to a
        # card's fights. The bridge passes a module-level function
        # (no import of the bridge from here). Signature:
        #   on_change(method_name, reason, card, week)
        # The callback is required to not raise; errors it raises are
        # its own counter target (NOT swallowed here).
        self._on_change = on_change
        self._ai_deferred_bookings: list = []
        self._upcoming_cards: dict = {}
        self._scheduled_fights: list = []
        self._journal: list = []
        self._counts = Counter()  # cumulative; never trimmed
        self._seq: int = 0

    def _fire(self, method, reason, card, week):
        """Run the on_change callback. Split out so every method that
        changes a card's fights calls exactly the same line."""
        if self._on_change is None:
            return
        self._on_change(method, reason, card, week)

    # ---------- journaling ----------
    def _caller_site(self, skip_frames: int = 2) -> str:
        frame = sys._getframe(skip_frames)
        fn = frame.f_code.co_filename.rsplit("/", 1)[-1]
        return f"{fn}:{frame.f_lineno}"

    def _push_entry(self, entry):
        """Append to journal with a 5000-entry cap; cumulative counts stay."""
        self._counts[entry["reason"]] += 1
        self._journal.append(entry)
        if len(self._journal) > self.JOURNAL_CAP:
            del self._journal[0:len(self._journal) - self.JOURNAL_CAP]

    def _journal_entry(self, store: str, reason: str, fight, extra=None,
                       _skip: int = 3):
        self._seq += 1
        wk = 0
        gs = getattr(self._bridge, "_game_state", None)
        if gs is not None:
            wk = int(getattr(gs, "week_number", 0) or 0)
        f1 = f2 = fid = None
        if isinstance(fight, dict):
            fid = fight.get("fight_id")
            f1  = fight.get("fighter1_id")
            f2  = fight.get("fighter2_id")
        entry = {
            "seq": self._seq,
            "week": wk,
            "fight_id": fid,
            "fighter1_id": f1,
            "fighter2_id": f2,
            "store": store,
            "reason": reason,
            "site": self._caller_site(_skip),
        }
        if extra:
            entry.update(extra)
        self._push_entry(entry)

    def unrouted_rebind(self, name: str, value):
        """Property setter hook: journals UNROUTED with the caller's line,
        then rebinds the ledger's own attribute."""
        self._seq += 1
        wk = 0
        gs = getattr(self._bridge, "_game_state", None)
        if gs is not None:
            wk = int(getattr(gs, "week_number", 0) or 0)
        self._push_entry({
            "seq": self._seq, "week": wk, "store": name,
            "reason": "UNROUTED",
            "site": self._caller_site(3),
            "fight_id": None, "fighter1_id": None, "fighter2_id": None,
        })
        setattr(self, name, value)

    # ---------- write methods (match design §3) ----------
    def queue(self, fight, reason: str = "QUEUED"):
        self._ai_deferred_bookings.append(fight)
        self._journal_entry("_ai_deferred_bookings", reason, fight)

    def place_on_card(self, card, fight, week, reason: str):
        card["fights"].append(fight)
        self._journal_entry(f"_upcoming_cards[{week}]['fights']", reason, fight,
                            extra={"week_of_card": week})
        self._fire("place_on_card", reason, card, week)

    def hand_off(self, card, fight, week):
        """Queue -> card. Appends to card and journals HANDOFF; does NOT
        touch the queue list. apply_drain() performs the queue removal."""
        card["fights"].append(fight)
        self._journal_entry("_ai_deferred_bookings", "HANDOFF", fight,
                            extra={"week_of_card": week})
        self._fire("hand_off", "HANDOFF", card, week)

    def drop_from_queue(self, fight, reason: str):
        """Journal only; apply_drain() performs the queue removal."""
        self._journal_entry("_ai_deferred_bookings", reason, fight)

    def set_card(self, week, new_card, fight_reason=None):
        """Whole-card assignment. If fight_reason is given, journal each
        fight in new_card with that reason (OPENING_CARD path). R3: any
        fight_id on the OLD card at this week that is absent from new_card
        is journaled with REPLACED_LOST (journal only, no behavior change)."""
        old_card = self._upcoming_cards.get(week)
        if isinstance(old_card, dict):
            old_fights = old_card.get("fights", []) or []
            new_fights = new_card.get("fights", []) if isinstance(new_card, dict) else []
            new_ids = {f.get("fight_id") for f in new_fights if isinstance(f, dict)}
            for f in old_fights:
                if not isinstance(f, dict): continue
                fid = f.get("fight_id")
                if fid is not None and fid not in new_ids:
                    self._journal_entry(
                        f"_upcoming_cards[{week}]['fights']",
                        "REPLACED_LOST", f,
                        extra={"week_of_card": week})
        self._upcoming_cards[week] = new_card
        if fight_reason is not None and isinstance(new_card, dict):
            for fight in new_card.get("fights", []) or []:
                self._journal_entry(
                    f"_upcoming_cards[{week}]['fights']",
                    fight_reason, fight,
                    extra={"week_of_card": week})
        # MAIN-EVENT1 F2: callback after any set_card. The caller may
        # pass fight_reason=None (no per-fight journaling) but the
        # card still changed.
        if isinstance(new_card, dict):
            self._fire("set_card", fight_reason or "SET_CARD_NONE",
                       new_card, week)

    def take_card(self, week, reason: str):
        """Pop the week's card. Journal each fight with reason. Return the
        popped card."""
        card = self._upcoming_cards.pop(week, None)
        if card is not None:
            for fight in card.get("fights", []) or []:
                self._journal_entry(
                    f"_upcoming_cards[{week}]['fights']",
                    reason, fight,
                    extra={"week_of_card": week})
        return card

    def rebuild_queue(self, new_queue, dropped_reason=None):
        """Replace the queue with new_queue; journal every item dropped
        (in current queue but not in new_queue) with dropped_reason."""
        if dropped_reason is not None:
            new_ids = {q.get("fight_id", "") for q in new_queue if isinstance(q, dict)}
            for q in self._ai_deferred_bookings:
                if not isinstance(q, dict): continue
                if q.get("fight_id", "") not in new_ids:
                    self._journal_entry(
                        "_ai_deferred_bookings", dropped_reason, q)
        self._ai_deferred_bookings = new_queue

    def apply_drain(self, drained_ids):
        """Remove items whose fight_id is in drained_ids. No new journal
        entries. This is the one place that removes drained/handed-off
        items from the queue — matches the pre-ledger filter at :17115."""
        if not drained_ids:
            return
        self._ai_deferred_bookings = [
            q for q in self._ai_deferred_bookings
            if q.get("fight_id", "") not in drained_ids
        ]

    # ---------- S2 methods (player-side writes + load) ----------
    def init_store(self, name: str, value):
        """Plain rebind of a store attribute. No journal entry."""
        setattr(self, name, value)

    def load_store(self, name: str, value):
        """Rebind a store attribute from save data. Before the rebind,
        journal one LOAD_RESET entry for this store (no fight); after
        the rebind, journal LOADED per fight. The journal entry's
        `store` field is the store name; for _upcoming_cards the value
        is {week: card} and each card's fights are journaled with
        week_of_card so the replay can attribute them."""
        self._journal_entry(name, "LOAD_RESET", None)
        setattr(self, name, value)
        if isinstance(value, dict):
            # _upcoming_cards: iterate each week's fights
            for wk, card in value.items():
                if not isinstance(card, dict): continue
                for fight in card.get("fights", []) or []:
                    self._journal_entry(f"_upcoming_cards[{wk}]['fights']",
                                        "LOADED", fight,
                                        extra={"week_of_card": wk})
        elif isinstance(value, list):
            for fight in value:
                self._journal_entry(name, "LOADED", fight)

    def add_player_fight(self, fight, reason: str):
        """Append to _scheduled_fights + journal the reason."""
        self._scheduled_fights.append(fight)
        self._journal_entry("_scheduled_fights", reason, fight)

    def remove_player_fight(self, fight, reason: str):
        """list.remove on _scheduled_fights + journal the reason."""
        self._scheduled_fights.remove(fight)
        self._journal_entry("_scheduled_fights", reason, fight)

    def finish_player_fights(self):
        """Rebuild _scheduled_fights filter at :3747 (weeks_until > 0).
        Journal WEEK_REACHED for each fight dropped."""
        kept = [f for f in self._scheduled_fights if f.get("weeks_until", 0) > 0]
        dropped = [f for f in self._scheduled_fights if f.get("weeks_until", 0) <= 0]
        for f in dropped:
            self._journal_entry("_scheduled_fights", "WEEK_REACHED", f)
        self._scheduled_fights = kept

    def replace_card_fights(self, card, week, new_fights, reason: str):
        """Replace card["fights"] with new_fights, journal `reason` per fight
        on the old list absent from the new list. Order/operands preserved
        at the call site — the comprehension stays there."""
        old_fights = card.get("fights", []) or []
        new_ids = {f.get("fight_id") for f in new_fights if isinstance(f, dict)}
        for f in old_fights:
            if not isinstance(f, dict): continue
            fid = f.get("fight_id")
            if fid is not None and fid not in new_ids:
                self._journal_entry(
                    f"_upcoming_cards[{week}]['fights']", reason, f,
                    extra={"week_of_card": week})
        card["fights"] = new_fights
        # MAIN-EVENT1 F2: callback on every replace (covers both
        # removals-via-comprehension and wholesale strips).
        self._fire("replace_card_fights", reason, card, week)

    def set_week(self, fight, week):
        """fight['week'] = week + journal SET_WEEK (no store change)."""
        fight["week"] = week
        self._journal_entry("_fight_week", "SET_WEEK", fight,
                            extra={"week_of_card": week})

    # ---------- read views ----------
    def journal(self):
        return list(self._journal)

    def journal_len(self):
        return len(self._journal)

    def journal_counts(self):
        """Cumulative counts by reason — never trimmed with the journal cap."""
        return dict(self._counts)
