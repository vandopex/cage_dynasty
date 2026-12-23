# simulation/fight_integration.py
# Module 16: Fight Integration
# Lines: ~850
#
# Bridges fight_engine and commentary systems for complete
# narrated fight simulation with play-by-play commentary.

"""
Cage Dynasty - Fight Integration Module

This module provides:
- Integrated fight simulation with live commentary
- Event-driven commentary generation
- Complete fight narratives with round-by-round breakdowns
- Fight result packaging with full stats and story
"""

import random
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass, field
from enum import Enum, auto

# Fight engine imports - only import what actually exists
from fight_engine import (
    # Core types
    Position, StrikeType, SubmissionType, GrapplingAction,
    STANDING_POSITIONS, CLINCH_POSITIONS, DOMINANT_POSITIONS,
    LEG_ENTANGLEMENT_POSITIONS, FRONT_HEADLOCK_POSITIONS,
    STRIKE_PROPERTIES,
    # State classes
    FighterAttributes, FighterState, FightState, FightConfig,
    RoundStats, FightResult, BodyPartDamage,
    # GAMEPLAN-DIAL-AGGR1 (SHIP2): dial infra now consumed for the
    # AGGRESSION dial + flash-KO scaling. See gameplan_design1.md §3/§4.
    Gameplan, dial_execution,
    # Functions
    get_available_strikes, get_available_submissions,
    get_available_grappling_actions, select_action,
    calculate_strike_success, calculate_strike_damage,
    calculate_grappling_success, apply_position_change,
    attempt_submission, process_submission_progress,
    score_round,
    # P5-A FINISH MODEL — one central stoppage check + naming table.
    # Replaces the twelve scattered accumulator-driven stoppage rolls
    # (F1-F7, F11-F13 in the P5-A census). See fight_engine.py
    # `check_stoppage` docstring for the naming table.
    check_stoppage,
    FINISH_CRITICAL_LINE_BASE, FINISH_LEG_KICK_ACCUM_THRESHOLD,
    # P5-B4 D19 — activity-tax scaling constants (fi:1747-1770).
    AGGRESSION_DRAIN_SCALE_FWD, AGGRESSION_DRAIN_SCALE_PATIENT,
    # V7 Balance Constants (centralized in fight_engine)
    # ENGINE-DEAD-KNOBS1 (2026-07-11): DAMAGE_MULTIPLIER import removed.
    # STAGE 0d (2026-07-12): FI_DAMAGE_MULTIPLIER module const also deleted.
    # FI reads config.damage_multiplier via the atomic config invariant
    # contract (see fight_engine.FightConfig docstring).
    # P5-A NOTE: FLASH_KO_* and TKO_GNP_* / TKO_STANDING_* constants
    # RETIRED as stoppage-decision dials. Kept as imports (harmless)
    # so downstream comments and references still resolve; the code
    # that ROLLED on them is now deleted, and check_stoppage does
    # the deciding. Names retained for provenance grepping.
    FLASH_KO_DAMAGE_THRESHOLD, FLASH_KO_BASE_CHANCE, FLASH_KO_MAX_CHANCE,
    TKO_GNP_HEALTH_THRESHOLD, TKO_GNP_BASE_CHANCE, TKO_GNP_MAX_CHANCE,
    TKO_STANDING_HEALTH_THRESHOLD, TKO_STANDING_BASE_CHANCE,
    # GROUND-STOPPAGE-FIX1 durability multiplier constants
    TKO_DURABILITY_FLOOR, TKO_DURABILITY_CHIN_DIVISOR,
    TKO_DURABILITY_HEART_DIVISOR, TKO_DURABILITY_COMPOSURE_DIVISOR,
    # STAGE 0d — atomic config invariant assertion
    _assert_sanctioned_config,
)

# DOC-STOP-OFF1 (Van 2026-12-21): module-top bind of the gated flag.
# Captured at fi import time. Shipped default is `False`; set to True on
# the `fight_engine` module BEFORE fi is imported if ON mode is required.
# Pattern mirrors fi's other module-top `from fight_engine import (...)`
# below — bare-name use inside the function body gives zero per-call
# cost (LOAD_GLOBAL on fi's module dict only).
from fight_engine import DOCTOR_STOPPAGES_ENABLED as _DOCTOR_STOPPAGES_ENABLED

# P3-4b — WINDOW MECHANISM registry (Stage 1 + Stage 2 flags).
# See cage_dynasty_web/window_registry.py for the row spec. The
# dispatch call is a no-op when WINDOWS_LOG_ENABLED is False.
import window_registry as _wreg
from window_registry import (
    dispatch_window_event as _win,
    CUT_ELBOW_STRIKE_VALUES as _CUT_ELBOW_STRIKES,
    CUT_BASE_CHANCE as _CUT_BASE_CHANCE,
    CUT_STRENGTH_DIVISOR as _CUT_STR_DIV,
    CUT_DOCTOR_STOP_STEP as _CUT_DOC_STEP,
    CUT_DOCTOR_STOP_MAX as _CUT_DOC_MAX,
    CUT_DOCTOR_HEART_DIVISOR as _CUT_DOC_HEART_DIV,
    CUT_DOCTOR_HEART_FLOOR as _CUT_DOC_HEART_FLOOR,
    SPRAWL_PUNISH_DAMAGE_MULT as _SPRAWL_PUNISH_MULT,
)


def _tko_durability_mult(defender):
    """GROUND-STOPPAGE-FIX1: shared durability multiplier for the
    TKO_GNP and TKO_STANDING accumulated-damage stoppage paths.
    Elite chin/heart/composure clamps to the floor (roughly halves the
    tko_chance); poor durability leaves it near base. Mirrors the shape
    used by the smaller accumulator paths (Path C/D/E) — this ship
    extends the same durability language to the two big paths and adds
    chin as a first-class factor across all of them."""
    return max(
        TKO_DURABILITY_FLOOR,
        1.0
        - getattr(defender, 'chin', 70) / TKO_DURABILITY_CHIN_DIVISOR
        - getattr(defender, 'heart', 70) / TKO_DURABILITY_HEART_DIVISOR
        - getattr(defender, 'composure', 70) / TKO_DURABILITY_COMPOSURE_DIVISOR,
    )

# STAGE 0d (2026-07-12) — FI_DAMAGE_MULTIPLIER module const DELETED.
# Damage now reads from config.damage_multiplier via the atomic config
# invariant contract (see fight_engine.FightConfig docstring). The
# ~8-week justification block that used to sit here was preserved
# verbatim in CLAUDE.md under "Fossils" before deletion — it argued
# from a loop-length premise measured false at Stage 0b C2 (both
# engines run 55 × 3 = 165 exchanges) and justified value 0.36 that
# was never the value in the code. Do NOT add it back.

# Define missing position sets locally
GROUND_TOP_POSITIONS = {
    Position.FULL_GUARD_TOP, Position.CLOSED_GUARD_TOP,
    Position.HALF_GUARD_TOP, Position.BUTTERFLY_GUARD_TOP,
    Position.SIDE_CONTROL_TOP, Position.MOUNT, Position.BACK_MOUNT,
    Position.NORTH_SOUTH_TOP, Position.CRUCIFIX_TOP, Position.TURTLE_TOP,
}

GROUND_BOTTOM_POSITIONS = {
    Position.FULL_GUARD_BOTTOM, Position.CLOSED_GUARD_BOTTOM,
    Position.HALF_GUARD_BOTTOM, Position.BUTTERFLY_GUARD_BOTTOM,
    Position.RUBBER_GUARD_BOTTOM,
    Position.SIDE_CONTROL_BOTTOM, Position.MOUNT_BOTTOM, Position.BACK_MOUNT_BOTTOM,
    Position.NORTH_SOUTH_BOTTOM, Position.CRUCIFIX_BOTTOM, Position.TURTLE_BOTTOM,
}

# STAMINA-LEVER2 (P3-4a): route _init_round's between-round fatigue
# penalty through FighterState.spend_stamina so it gains the K×g drain
# scaling. C20 (2026-09-04, Van): True — closes the fi:623/625 K×g
# bypass. P3-5 calibration may retune the drain constants but this
# routing stays live.
LEVER2_FATIGUE_ROUTING = True

# Define missing helper functions locally
def get_position_control(position: Position) -> str:
    """Get who has control in a position."""
    if position in DOMINANT_POSITIONS or position in GROUND_TOP_POSITIONS:
        return "top"
    elif position in GROUND_BOTTOM_POSITIONS:
        return "bottom"
    elif position in STANDING_POSITIONS or position in CLINCH_POSITIONS:
        return "neutral"
    elif position in LEG_ENTANGLEMENT_POSITIONS:
        return "neutral"
    return "neutral"

def get_style_action_weights(style) -> Dict[str, float]:
    """Action weight multipliers by fighting style.
    Applied on top of base select_action weights.
    Grapplers get more submission/grapple; strikers more striking.
    Mirrors the inline dict in fight_engine.select_action."""
    weights = {
        "ORTHODOX_BOXER":    {"strike":1.4,"grapple":0.7,"submission":0.3},
        "KICKBOXER":         {"strike":1.4,"grapple":0.7,"submission":0.3},
        "MUAY_THAI":         {"strike":1.3,"grapple":0.9,"submission":0.4},
        "PRESSURE_FIGHTER":  {"strike":1.2,"grapple":1.0,"submission":0.4},
        "COUNTER_STRIKER":   {"strike":1.3,"grapple":0.8,"submission":0.3},
        "POINT_FIGHTER":     {"strike":1.4,"grapple":0.6,"submission":0.2},
        "KARATE":            {"strike":1.3,"grapple":0.7,"submission":0.3},
        "WRESTLER":          {"strike":0.8,"grapple":1.4,"submission":0.9},
        "BJJ_SPECIALIST":    {"strike":0.6,"grapple":1.2,"submission":2.0},
        "SAMBO":             {"strike":0.9,"grapple":1.3,"submission":1.4},
        "JUDO":              {"strike":0.8,"grapple":1.5,"submission":0.9},
        "GROUND_AND_POUND":  {"strike":1.0,"grapple":1.4,"submission":0.6},
        "SPRAWL_AND_BRAWL":  {"strike":1.3,"grapple":0.7,"submission":0.4},
        "CLINCH_FIGHTER":    {"strike":1.0,"grapple":1.3,"submission":0.7},
        "BRAWLER":           {"strike":1.3,"grapple":0.8,"submission":0.4},
        "HYBRID":            {"strike":1.0,"grapple":1.0,"submission":0.8},
        "STRIKER":           {"strike":1.4,"grapple":0.7,"submission":0.3},
        "BALANCED":          {"strike":1.0,"grapple":1.0,"submission":1.0},
    }
    s = getattr(style, 'name', '') or str(style)
    return weights.get(s.upper(),
        {"strike":1.0,"grapple":1.0,"submission":1.0})

# Event logging types
class FightEventType(Enum):
    """Types of events that can occur in a fight."""
    STRIKE = auto()
    TAKEDOWN = auto()
    SUBMISSION_ATTEMPT = auto()
    POSITION_CHANGE = auto()
    KNOCKDOWN = auto()
    FINISH = auto()

def create_event(event_type: FightEventType, **kwargs) -> Dict[str, Any]:
    """Create a fight event dictionary."""
    return {"type": event_type, **kwargs}

# Core types
from core.types import FightingStyle  # For style support

# Commentary imports
from commentary import (
    ActionType, DamageLevel, EventSignificance,
    FightContext, FightEvent, RoundSummary,
    FightCommentarySystem,
    create_commentary_system,
)


# ============================================================================
# NARRATED FIGHT RESULT
# ============================================================================

@dataclass
class NarratedFightResult:
    """
    Complete fight result with commentary and narrative.
    
    Combines fight_engine's FightResult with commentary system's
    narrative output for a complete fight package.
    """
    # Core result
    winner_id: Optional[str]
    winner_name: str
    loser_id: Optional[str]
    loser_name: str
    method: str
    sub_type: str = ""      # Submission type e.g. "rear_naked_choke", "" for non-subs

    # Timing
    finish_round: Optional[int] = None
    finish_time: Optional[str] = None
    total_rounds: int = 3
    
    # Scoring (for decisions)
    judge_scores: List[Tuple[int, int]] = field(default_factory=list)
    decision_type: Optional[str] = None
    
    # Stats per round
    fighter1_stats: List[Dict[str, Any]] = field(default_factory=list)
    fighter2_stats: List[Dict[str, Any]] = field(default_factory=list)
    
    # Final states
    fighter1_final_health: float = 100.0
    fighter2_final_health: float = 100.0
    
    # Commentary & Narrative
    round_summaries: List[Dict[str, Any]] = field(default_factory=list)
    key_moments: List[Dict[str, Any]] = field(default_factory=list)
    full_commentary: str = ""
    fight_narrative: str = ""
    
    # Bonus tracking
    fight_of_night: bool = False
    performance_bonus: bool = False
    
    @property
    def is_finish(self) -> bool:
        return "Decision" not in self.method and self.method != "Draw"
    
    @property
    def is_decision(self) -> bool:
        return "Decision" in self.method
    
    @property
    def is_draw(self) -> bool:
        return self.method == "Draw"
    
    def get_summary(self) -> str:
        """Get a brief summary of the fight"""
        if self.is_finish:
            return f"{self.winner_name} def. {self.loser_name} via {self.method} (R{self.finish_round}, {self.finish_time})"
        elif self.is_draw:
            return f"{self.winner_name} vs {self.loser_name} - Draw"
        else:
            scores = ", ".join([f"{s1}-{s2}" for s1, s2 in self.judge_scores])
            return f"{self.winner_name} def. {self.loser_name} via {self.decision_type} Decision ({scores})"
    
    def to_dict(self) -> Dict[str, Any]:
        """Export to dictionary"""
        return {
            "winner_id": self.winner_id,
            "winner_name": self.winner_name,
            "loser_id": self.loser_id,
            "loser_name": self.loser_name,
            "method": self.method,
            "finish_round": self.finish_round,
            "finish_time": self.finish_time,
            "total_rounds": self.total_rounds,
            "judge_scores": self.judge_scores,
            "decision_type": self.decision_type,
            "fighter1_stats": self.fighter1_stats,
            "fighter2_stats": self.fighter2_stats,
            "round_summaries": self.round_summaries,
            "key_moments": self.key_moments,
            "fight_of_night": self.fight_of_night,
            "performance_bonus": self.performance_bonus,
            "summary": self.get_summary()
        }


# ============================================================================
# ACTION TYPE MAPPING
# ============================================================================

def strike_to_action_type(strike: StrikeType) -> ActionType:
    """Map strike type to commentary action type"""
    kick_strikes = {
        StrikeType.LEG_KICK, StrikeType.BODY_KICK, StrikeType.HEAD_KICK,
        StrikeType.FRONT_KICK, StrikeType.SIDE_KICK, StrikeType.SPINNING_BACK_KICK,
        StrikeType.WHEEL_KICK, StrikeType.AXE_KICK, StrikeType.CALF_KICK,
        StrikeType.OBLIQUE_KICK
    }
    
    gnp_strikes = {
        StrikeType.GNP_PUNCH, StrikeType.GNP_HAMMER_FIST, StrikeType.GNP_ELBOW,
        StrikeType.ELBOW_UPWARD  # Ground elbow from bottom position
    }
    
    clinch_strikes = {
        StrikeType.CLINCH_KNEE, StrikeType.CLINCH_ELBOW, StrikeType.DIRTY_BOXING,
        StrikeType.KNEE_BODY, StrikeType.KNEE_HEAD
    }
    
    if strike in kick_strikes:
        return ActionType.KICK
    elif strike in gnp_strikes:
        return ActionType.GROUND_STRIKE
    elif strike in clinch_strikes:
        return ActionType.CLINCH_STRIKE
    else:
        return ActionType.STRIKE


def grappling_to_action_type(action: GrapplingAction) -> ActionType:
    """Map grappling action to commentary action type"""
    takedowns = {
        GrapplingAction.SINGLE_LEG, GrapplingAction.DOUBLE_LEG,
        GrapplingAction.BODY_LOCK_TAKEDOWN, GrapplingAction.HIP_TOSS,
        GrapplingAction.TRIP, GrapplingAction.SLAM, GrapplingAction.SUPLEX
    }
    
    sweeps = {
        GrapplingAction.SCISSOR_SWEEP, GrapplingAction.FLOWER_SWEEP,
        GrapplingAction.BUTTERFLY_SWEEP, GrapplingAction.ELEVATOR_SWEEP,
        GrapplingAction.HIP_BUMP
    }
    
    escapes = {
        GrapplingAction.SHRIMP_ESCAPE, GrapplingAction.BRIDGE_ESCAPE,
        GrapplingAction.ELBOW_ESCAPE, GrapplingAction.GRANBY_ROLL,
        GrapplingAction.CLINCH_BREAK  # Escaping the clinch
    }
    
    clinch_actions = {
        GrapplingAction.CLINCH_ENTRY, GrapplingAction.PUSH_TO_CAGE
    }
    
    if action in takedowns:
        return ActionType.TAKEDOWN
    elif action in sweeps:
        return ActionType.SWEEP
    elif action in escapes:
        return ActionType.ESCAPE
    elif action in clinch_actions:
        return ActionType.CLINCH
    elif action == GrapplingAction.STAND_UP or action == GrapplingAction.TECHNICAL_STANDUP:
        return ActionType.STAND_UP
    else:
        return ActionType.POSITION_ADVANCE


# ============================================================================
# P3-3 INITIATIVE DAMPER (D13 sensitivity target: +1SD speed → ~+8pp twin
# decided-share, not +49pp per F2). Speed enters initiative dampened via
# K_SPEED_INIT applied to (speed − 50) so speed=50 contributes 0 and the
# ±10 randint stays a meaningful jitter over the speed term. Iterated at
# the P3-3 §5c gate. Coin-flip tie-break (F1 fix, C16) unchanged.
# ============================================================================
K_SPEED_INIT = 0.35   # starting value; sweep at gate 5c against +8pp ±3


# ============================================================================
# INTEGRATED FIGHT SIMULATOR
# ============================================================================

class NarratedFightSimulator:
    """
    Simulates fights with integrated commentary.
    
    Combines the fight_engine's simulation with the commentary
    system to produce complete narrated fight experiences.
    """
    
    def __init__(
        self,
        fighter1: FighterAttributes,
        fighter2: FighterAttributes,
        config: Optional[FightConfig] = None,
        verbose: bool = True,
        corner_bonus_f1: float = 0.0,
        corner_bonus_f2: float = 0.0,
        starting_stamina_f1: float = 100.0,
        starting_stamina_f2: float = 100.0,
        gameplan_f1: Optional[Gameplan] = None,
        gameplan_f2: Optional[Gameplan] = None,
        card_slot: str = "prelim",
        is_main_event: bool = False,
        intro_f1: Optional[dict] = None,
        intro_f2: Optional[dict] = None,
        heat_level: int = 0,
    ):
        self.fighter1 = fighter1
        self.fighter2 = fighter2
        # C46 SAVELOAD1 T5 fix (2026-09-06): this fallback was pinned to
        # FI_FALLBACK (55, 0.48, 6) by `ba8cece` (2026-07-12 13:35:46
        # -0700, atomic-config-invariant assertion). cc classification
        # under Van's ruling: DRIFT of the pre-C45 default. Van ruled
        # drop damage_multiplier; cc scope-addition also drops
        # standup_threshold=6 (a no-config fallback should inherit the
        # WHOLE default, not partial — same class of hidden drift as
        # the dm pin). Van approved the scope-addition 2026-09-06.
        # Result: fallback inherits new LIVE_PLAY (55, 0.24, 10).
        # Production bridge always passes an explicit config, so this
        # fallback is reached only by direct-instantiation harness/test
        # paths (statement from code read, not measurement).
        self.config = config or FightConfig(
            scheduled_rounds=3,
        )
        # P3-4b Stage 2b — heat wiring, ported from fe:4243-4263.
        # At heat_level=0 all tiered branches are False → all mults=1.0
        # and bonuses=0.0 → byte-inert. Only the damage multiplier is
        # actually consumed downstream (matches fe's ONLY wired
        # channel; composure and aggression bonuses are dead-in-fe as
        # of C20 — filed in census.md Part B, item 10). Composite/
        # damage scaler applied per D13 discipline via config.replace.
        self.heat_level = int(heat_level or 0)
        _heat_damage_mult = 1.0
        _heat_composure_penalty = 0
        _heat_aggression_bonus = 0.0
        if self.heat_level > 80:
            _heat_damage_mult = 1.20
            _heat_composure_penalty = 12
            _heat_aggression_bonus = 0.20
        elif self.heat_level > 60:
            _heat_damage_mult = 1.15
            _heat_composure_penalty = 8
            _heat_aggression_bonus = 0.15
        elif self.heat_level > 40:
            _heat_damage_mult = 1.10
            _heat_composure_penalty = 5
            _heat_aggression_bonus = 0.10
        elif self.heat_level > 20:
            _heat_damage_mult = 1.05
            _heat_composure_penalty = 3
            _heat_aggression_bonus = 0.05
        self._heat_damage_mult = _heat_damage_mult
        self._heat_composure_penalty = _heat_composure_penalty
        self._heat_aggression_bonus = _heat_aggression_bonus
        # NOTE: fe applies heat_damage_mult via config.replace at
        # fe:4335-4338. That path collides with fi's atomic config
        # invariant assertion (_assert_sanctioned_config at fi:572)
        # because the replaced damage_multiplier no longer sits in
        # _SANCTIONED_TRIPLES. To port heat WITHOUT retuning the
        # sanctioned allowlist (out of P3-4b scope), the multiplier
        # is applied inline at the fi damage-read site (fi:~924)
        # where `damage * self.config.damage_multiplier` is computed.
        # Composite discipline preserved: heat multiplies the damage
        # AFTER the config damage_multiplier lands, before all other
        # damage mults compose on top. At heat_level=0 the mult is
        # 1.0 and the inline branch is a byte-inert *= 1.0.
        self.verbose = verbose

        # COMMENTARY-ENTRANCES1: fight-open surface data. Stored and
        # forwarded to create_commentary_system below. Defaults keep
        # non-opted callers byte-identical to pre-ENTRANCES1.
        self._card_slot = card_slot or "prelim"
        self._entrances_is_main_event = bool(is_main_event)
        self._intro_f1 = intro_f1 or {}
        self._intro_f2 = intro_f2 or {}

        # GAMEPLAN-DIAL-AGGR1: per-fighter tendency dial. Threaded to
        # select_action + _determine_initiative. Stored verbatim; None
        # means "no gameplan" (SHIP1 additive contract) — no mutation
        # below either.
        self._gameplan_f1 = gameplan_f1
        self._gameplan_f2 = gameplan_f2
        # P3-4e — stash BASE tendency (immutable snapshot of the plan
        # the fighter entered with). Rules table + IQ execution both
        # need it: rules apply deltas relative to the fight-open dial;
        # IQ execution's drift-when-rocked target is the base tendency
        # (fighter reverts to their identity plan under duress).
        # Non-frozen shallow copy via re-construction — Gameplan is
        # frozen so we cannot mutate, but we can hold the reference.
        self._tendency_f1 = gameplan_f1
        self._tendency_f2 = gameplan_f2
        # P3-4e — IQ execution drift-applied trackers (one per rock
        # episode). Reset to False when the fighter stops being rocked.
        self._iq_drift_applied_f1 = False
        self._iq_drift_applied_f2 = False

        # GAMEPLAN-DIAL-AGGR1 · AGGRESSION pre-fight stat mutation.
        # Applied ONCE at fight start (cannot compound over exchanges —
        # the compounding was the root cause of finish-rate inflation
        # that the tuning arc exposed on realistic populations).
        # Forward → attacker +4 boxing, +4 kicks (harder strikes).
        # Patient → +4 striking_defense (harder to hit).
        # Neutral / None → no mutation.
        # Not IQ-gated: plan-set stat posture is inherent to the plan,
        # not skill-execution. Safe to mutate the throwaway
        # FighterAttributes constructed per fight by the bridge /
        # harness (mirrors _apply_corner_prefight_buff pattern).
        for _fa, _gp in ((fighter1, gameplan_f1), (fighter2, gameplan_f2)):
            if _gp is None:
                continue
            _agg = int(getattr(_gp, 'aggression', 0) or 0)
            if _agg > 0:
                _fa.boxing = min(99, int(getattr(_fa, 'boxing', 60)) + 4)
                _fa.kicks  = min(99, int(getattr(_fa, 'kicks',  60)) + 4)
            elif _agg < 0:
                _fa.striking_defense = min(99,
                    int(getattr(_fa, 'striking_defense', 60)) + 4)

        # Cornering bonuses (0.0 to 0.5 scale)
        # Affects between-round recovery and composure when hurt
        self.corner_bonus_f1 = max(0.0, min(0.5, corner_bonus_f1))
        self.corner_bonus_f2 = max(0.0, min(0.5, corner_bonus_f2))

        # Pre-fight stamina (set by fatigue from training camp).
        # Fresh fighters start at 100; tired fighters start lower.
        self.starting_stamina_f1 = starting_stamina_f1
        self.starting_stamina_f2 = starting_stamina_f2

        # Per-round stamina recovery penalty from fatigue level.
        # Mirrors get_cardio_recovery_penalty() bucketing:
        # FRESH=0, RESTED=0, READY=1, TIRED=2, EXHAUSTED=4
        def _fatigue_to_penalty(s: float) -> float:
            if s >= 95: return 0.0
            if s >= 88: return 0.0
            if s >= 78: return 1.0
            if s >= 65: return 2.0
            return 4.0
        self._fatigue_penalty_f1 = _fatigue_to_penalty(starting_stamina_f1)
        self._fatigue_penalty_f2 = _fatigue_to_penalty(starting_stamina_f2)
        
        # Initialize commentary system
        # COMMENTARY-ENTRANCES1: thread card_slot + per-fighter intro
        # dicts so emit_fight_open can select the right pool.
        # COMMENTARY-GAMEPLAN-CONTRAST1: additionally thread each
        # side's Gameplan as a small dict so the commentary can detect
        # style-vs-plan contrast and fire mid-fight callouts. None
        # gameplans → empty dicts → no contrast possible → silent.
        def _gp_to_dict(_gp):
            if _gp is None:
                return {}
            return {
                "preset":     str(getattr(_gp, "preset_name", "") or ""),
                "aggression": int(getattr(_gp, "aggression", 0) or 0),
                "range_bias": int(getattr(_gp, "range_bias", 0) or 0),
            }
        self.commentary = create_commentary_system(
            fighter1_name=fighter1.name,
            fighter2_name=fighter2.name,
            total_rounds=self.config.scheduled_rounds,
            is_title_fight=self.config.is_title_fight,
            exchanges_per_round=self.config.exchanges_per_round,
            card_slot=self._card_slot,
            is_main_event=self._entrances_is_main_event,
            fighter1_data=self._intro_f1,
            fighter2_data=self._intro_f2,
            fighter1_gameplan=_gp_to_dict(gameplan_f1),
            fighter2_gameplan=_gp_to_dict(gameplan_f2),
        )
        
        # Fight state
        self.fighter1_state: Optional[FighterState] = None
        self.fighter2_state: Optional[FighterState] = None
        self.fight_state: Optional[FightState] = None
        
        # Round tracking
        self.current_round = 0
        self.round_stats: Dict[str, RoundStats] = {}
        self.all_round_stats: List[Dict[str, RoundStats]] = []
        self.round_scores: List[Tuple[int, int]] = []
        
        # Result tracking
        self.finished = False
        self.finish_result: Optional[Tuple[str, str]] = None  # (winner_id, method)
        self.finish_round: Optional[int] = None
        self.finish_exchange: Optional[int] = None
    
    def _init_fight(self):
        """Initialize fight state"""
        # COMMENTARY-RNG-DECOUPLE (2026-07-12): seed self.commentary.rng
        # from ONE unconditional draw off the shared `random` sim stream.
        # This must land BEFORE any commentary method fires
        # (self.commentary.emit_fight_open() below is the first) and MUST
        # execute regardless of whether commentary generation is enabled.
        # The unconditional draw is the whole trick — the sim stream
        # advances by exactly 1 per fight, always, so commentary-on vs
        # commentary-off produce byte-identical fight outcomes under the
        # same top-level seed. If this draw ever becomes conditional,
        # the coupling this ship removed comes back silently.
        self.commentary.rng.seed(random.getrandbits(64))

        # STAGE 0d — assert the atomic config invariant at fight-start.
        # Fires on every FI call site (bridge live-play, FI-no-config
        # fallback, direct callers). See fight_engine.FightConfig
        # docstring + _assert_sanctioned_config for the full contract.
        _assert_sanctioned_config(self.config)

        # Create fighter states
        # RECOVERY-WIRE1 (2026-08-30): recovery_rating passed per-fighter,
        # mirroring fe.simulate_fight at fe:4060-4074. Pre-fix this kwarg
        # was omitted → FighterState.recovery_rating fell to class default
        # 50 (fe:565), making per-fighter recovery a dead input to the
        # between-round refill formula at fe:614-631 on the live-play path.
        # G1F F2 measurement: 1,114 refill events across 20 fighters had
        # variance of recovery_rating_consumed = 0. See CLAUDE.md C7 filing.
        # P3-4c — chin_rating + composure_rating passed per-fighter,
        # mirroring the RECOVERY-WIRE1 pattern. Defaults on
        # FighterState are 60 (neutral); passing here makes the
        # per-attribute chin/composure available to the KD/rock/
        # rocked-exploit wiring. Byte-inert until
        # FI_CHIN_WIRING_ENABLED / FI_COMPOSURE_WIRING_ENABLED
        # are flipped True — the mults collapse to 1.0/0.5.
        self.fighter1_state = FighterState(
            fighter_id=self.fighter1.fighter_id,
            name=self.fighter1.name,
            health=100.0 + self.fighter1.chin * 0.5,
            stamina=self.starting_stamina_f1,
            recovery_rating=self.fighter1.recovery,
            cardio_rating=self.fighter1.cardio,
            chin_rating=self.fighter1.chin,
            composure_rating=self.fighter1.composure,
        )

        self.fighter2_state = FighterState(
            fighter_id=self.fighter2.fighter_id,
            name=self.fighter2.name,
            health=100.0 + self.fighter2.chin * 0.5,
            stamina=self.starting_stamina_f2,
            recovery_rating=self.fighter2.recovery,
            cardio_rating=self.fighter2.cardio,
            chin_rating=self.fighter2.chin,
            composure_rating=self.fighter2.composure,
        )
        
        # Create fight state
        self.fight_state = FightState(
            fighter1=self.fighter1_state,
            fighter2=self.fighter2_state,
            position=Position.STANDING_OPEN
        )
        
        self.finished = False
        self.finish_result = None
        self.all_round_stats = []
        self.round_scores = []

        # COMMENTARY-ENTRANCES1: card-position line + slot-scaled
        # fighter entrances, emitted once at fight open BEFORE the
        # AGGRESSION-NARRATION1 intent lines below and before the
        # first start_round. Idempotent — subsequent _init_fight
        # calls (shouldn't happen, but safe) no-op.
        self.commentary.emit_fight_open()

        # AGGRESSION-NARRATION1: fight-open framing line per side, only
        # if that side has an active Gameplan with non-zero aggression.
        # Intent-only prose — states the plan going in, never asserts
        # a strike or position — so it cannot contradict the sim.
        # Silent for None / neutral: BALANCED, unset, and (this ship)
        # every AI side all skip. Appended before any round marker so
        # the watched-fight assembler treats it as pre-round intro.
        for _fa, _gp in ((self.fighter1, self._gameplan_f1),
                         (self.fighter2, self._gameplan_f2)):
            if _gp is None:
                continue
            _agg = int(getattr(_gp, 'aggression', 0) or 0)
            if _agg > 0:
                _forward_lines = [
                    f"{_fa.name} walks him down — the plan is to press the pace.",
                    f"{_fa.name} looks to force the fight from the opening bell.",
                    f"{_fa.name} is here to cut the cage off and make him work.",
                ]
                self.commentary.commentary_log.append(self.commentary.rng.choice(_forward_lines))
            elif _agg < 0:
                # Patient framing — dial is aggression only, no counter
                # mechanic in the engine, so language stays on
                # patience/shot-selection, not counter-striking promise.
                _patient_lines = [
                    f"{_fa.name} stays measured — content to pick his shots.",
                    f"{_fa.name} plans to stay patient and make him lead.",
                    f"{_fa.name} keeps it sharp, waiting for the opening.",
                ]
                self.commentary.commentary_log.append(self.commentary.rng.choice(_patient_lines))

        # COMMENTARY-GAMEPLAN-CONTRAST1: detect style-vs-plan contrast
        # per side and roll Mode A/Mode B. Mode B appends a pre-fight
        # setup line here. Silent when no contrast is armed. Called
        # AFTER the AGGRESSION-NARRATION1 intent block so the setup
        # line lands after the fighter's stated intent — natural read.
        self.commentary.emit_gameplan_setup()

    def _apply_aggression_rules(self) -> None:
        """P3-4e — 4-rule circumstance table. Behind
        FI_AGGRESSION_RULES_ENABLED (default False, byte-inert OFF).

        Called at the top of _init_round (BEFORE the round's first
        exchange fires). Reads:
          - self.round_scores (populated by prior rounds' scoring)
          - self.fighter{1,2}_state (health/stamina/is_rocked)
          - self._gameplan_f{1,2} (current plan; may be None)
          - self._tendency_f{1,2}  (base tendency, stashed at
            __init__; the "sticky" identity plan the fighter drifts
            back to)

        Rules (all IQ-gated via dial_execution AT R3+ where the rule
        applies — high-IQ fighters DEPLOY the rule, low-IQ fighters
        miss the read):

        R1 — BEHIND ON CARDS entering final round
             (current_round == scheduled_rounds AND behind by ≥1 pt)
             → aggression up +1 (clamped to +1). Legible: "he knows
             he needs a finish". Commentary hook: 'rules_r1_press'.

        R2 — POOR CHIN vs BIG-POWER opponent (chin ≤ 60 AND
             opponent.power ≥ 80) → aggression down -1 (clamped).
             Legible: "protect the chin, don't trade with the puncher".
             Commentary hook: 'rules_r2_protect'.

        R3 — OPPONENT VISIBLY GASSED (opponent stamina ≤ 25 AND
             current_round ≥ 2) → aggression up +1. Legible: "push
             the pace while they're breathing hard".
             Commentary hook: 'rules_r3_press_gassed'.

        R4 — BIG FAVORITE CRUISING WITH A LEAD (ahead by ≥2 pts AND
             current_round == scheduled_rounds AND own health > 70)
             → aggression down toward 0 (coast, don't take risks).
             Legible: "run out the clock". Commentary hook:
             'rules_r4_coast'.

        Order: R2 (chin protect) → R4 (coast) → R1 (need finish) →
        R3 (press gassed). Multiple rules can fire; final aggression
        is CLAMPED to [-1, +1] after all applied.

        Byte-inert when the flag is OFF (early return before any
        mutation or RNG consumption). When ON but no rule triggers,
        also byte-inert (early return before Gameplan reconstruction).
        """
        try:
            import window_registry as _wreg_ar
            if not _wreg_ar.FI_AGGRESSION_RULES_ENABLED:
                return
        except ImportError:
            return

        _current = self.current_round
        _sched = self.config.scheduled_rounds
        _is_final = (_current == _sched)
        _rock = getattr(self.fighter1_state, 'is_rocked', False)  # unused; docstring anchor

        # For each fighter, compute a base_delta from R1-R4, then
        # rebuild Gameplan if delta != 0.
        for _slot in (1, 2):
            if _slot == 1:
                _me_gp = self._gameplan_f1
                _me_state = self.fighter1_state
                _opp = self.fighter2
                _opp_state = self.fighter2_state
                _tend = getattr(self, '_tendency_f1', None)
                _me_attrs = self.fighter1
            else:
                _me_gp = self._gameplan_f2
                _me_state = self.fighter2_state
                _opp = self.fighter1
                _opp_state = self.fighter1_state
                _tend = getattr(self, '_tendency_f2', None)
                _me_attrs = self.fighter2

            if _me_gp is None:
                # Fighter had no plan (None-collapsed) — rules still
                # fire from a synthetic (0,0) base so a Balanced
                # fighter can push when the opponent gasses.
                _base_aggr = 0
                _base_range = 0
                _preset = "BALANCED"
            else:
                _base_aggr = int(getattr(_me_gp, 'aggression', 0) or 0)
                _base_range = int(getattr(_me_gp, 'range_bias', 0) or 0)
                _preset = getattr(_me_gp, 'preset_name', 'BALANCED')

            _new_aggr = _base_aggr
            _fired = []  # rule labels that triggered

            # Score totals from prior rounds — R1 + R4 need these.
            if self.round_scores:
                if _slot == 1:
                    _my_total = sum(s[0] for s in self.round_scores)
                    _opp_total = sum(s[1] for s in self.round_scores)
                else:
                    _my_total = sum(s[1] for s in self.round_scores)
                    _opp_total = sum(s[0] for s in self.round_scores)
            else:
                _my_total = 0
                _opp_total = 0

            # R2 — chin vs power (fires whenever it's true; no round gate).
            _my_chin = int(getattr(_me_attrs, 'chin', 70) or 70)
            _opp_power = int(getattr(_opp, 'power', 70) or 70)
            if _my_chin <= 60 and _opp_power >= 80:
                _new_aggr -= 1
                _fired.append('rules_r2_protect')

            # R4 — cruising with lead in final round + healthy.
            _my_hp_now = getattr(_me_state, 'health', 100.0) or 100.0
            if (_is_final and (_my_total - _opp_total) >= 2
                    and _my_hp_now > 70):
                # Coast — pull aggression toward 0 (not below).
                if _new_aggr > 0:
                    _new_aggr = 0
                    _fired.append('rules_r4_coast')

            # R1 — behind on cards entering final round.
            if _is_final and (_opp_total - _my_total) >= 1:
                _new_aggr += 1
                _fired.append('rules_r1_press')

            # R3 — opponent gassed AND hurt.
            # P5-B3 fix: pre-fix R3 fired at ~45-51% (step0 measurement) on
            # symmetric-cardio fixtures because the stamina threshold alone
            # was too permissive. Real "smells blood" moments require a
            # hurt signal too — opponent rocked OR they've dropped a
            # knockdown this round. Structural change only; magnitude for
            # P5-C.
            _opp_stam = getattr(_opp_state, 'stamina', 100.0) or 100.0
            _opp_rocked = bool(getattr(_opp_state, 'is_rocked', False))
            _opp_kd_this = int(getattr(_opp_state,
                                        'knockdowns_this_round', 0) or 0)
            _opp_hurt = _opp_rocked or _opp_kd_this > 0
            if _opp_stam <= 25 and _current >= 2 and _opp_hurt:
                _new_aggr += 1
                _fired.append('rules_r3_press_gassed')

            _new_aggr = max(-1, min(+1, _new_aggr))
            if _new_aggr == _base_aggr:
                continue

            # Rebuild Gameplan with adjusted aggression.
            _new_preset = _preset  # keep preset label; only dial swings
            _new_gp = Gameplan(
                aggression=_new_aggr,
                range_bias=_base_range,
                finish_seek=int(getattr(_me_gp, 'finish_seek', 0)
                                 if _me_gp else 0),
                preset_name=_new_preset,
            )
            if _slot == 1:
                self._gameplan_f1 = _new_gp
            else:
                self._gameplan_f2 = _new_gp

            # Commentary hook — legible narration. Uses the
            # commentary_log append pattern to match §5a's escape
            # drama; commentary system's structured hook not required.
            try:
                _fname = getattr(_me_attrs, 'name', 'Fighter')
                # P5-B3 rename: collision-proof phrasings. Pre-fix "smells
                # blood" (R3) and "knows they need a finish" (R1) collided
                # with ambient commentary corpus (narrative/commentary.py
                # lines 901, 1589, 1887, 3880). New phrases grep-verified
                # for zero substring collisions against narrative/*.py and
                # cage_dynasty_web/*.py.
                _hook_names = {
                    'rules_r1_press': f"{_fname} enters must-win minutes and cranks the output.",
                    'rules_r2_protect': f"{_fname}'s corner calls for tactical distance against the puncher.",
                    'rules_r3_press_gassed': f"{_fname} reads the gas tank and steps up the tempo.",
                    'rules_r4_coast': f"{_fname} banks the scorecard and manages the remaining minutes.",
                }
                for _hn in _fired:
                    _line = _hook_names.get(_hn)
                    if _line and hasattr(self.commentary, 'commentary_log'):
                        self.commentary.commentary_log.append(_line)
            except Exception:
                pass

    def _apply_iq_execution(self) -> None:
        """P3-4e — plan-adherence lane (FIGHT_IQ). Behind
        FI_IQ_EXECUTION_ENABLED (default False, byte-inert OFF).

        Called at the top of each exchange. When a fighter's
        `is_rocked` flag rises to True (rocked event), low-IQ fighters
        DRIFT their aggression toward the tendency baseline / brawling
        (+1 forward — panic response), and high-IQ fighters STICK to
        the current plan.

        Drift trigger: fighter's `is_rocked` state True AND we haven't
        applied drift yet for THIS rock episode (tracked via
        self._iq_drift_applied_f{1,2}). Resets to False when the fighter
        stops being rocked (rock_duration expires or health regens).

        Drift magnitude, IQ-gated:
          - IQ < 50: full drift to aggression=+1 (blind rage / brawler
            panic — abandon everything and swing).
          - IQ 50-79: partial — from patient (-1) drift to 0; from
            neutral drift to +1; from forward stay forward.
          - IQ 80+: NO drift (high-IQ fighters stick to the plan;
            "elite composure under pressure").

        Byte-inert when flag OFF (early return). Byte-inert when
        no fighter is currently rocked-with-un-applied-drift.
        """
        try:
            import window_registry as _wreg_iqe
            if not _wreg_iqe.FI_IQ_EXECUTION_ENABLED:
                return
        except ImportError:
            return

        for _slot in (1, 2):
            if _slot == 1:
                _me_state = self.fighter1_state
                _me_attrs = self.fighter1
                _gp_attr = '_gameplan_f1'
                _drift_attr = '_iq_drift_applied_f1'
            else:
                _me_state = self.fighter2_state
                _me_attrs = self.fighter2
                _gp_attr = '_gameplan_f2'
                _drift_attr = '_iq_drift_applied_f2'

            _is_rocked = bool(getattr(_me_state, 'is_rocked', False))

            # Reset drift-tracker when rock clears — next rock event
            # gets a fresh drift-attempt.
            _drifted = getattr(self, _drift_attr, False)
            if not _is_rocked:
                if _drifted:
                    setattr(self, _drift_attr, False)
                continue

            if _drifted:
                # Already applied for this rock episode.
                continue

            # Rock is active + haven't drifted yet — evaluate.
            _iq = int(getattr(_me_attrs, 'fight_iq', 65) or 65)
            _me_gp = getattr(self, _gp_attr)
            if _me_gp is None:
                # Fighter had no plan — construct a synthetic one to
                # drift from (only if IQ is low enough to actually drift).
                if _iq >= 80:
                    setattr(self, _drift_attr, True)
                    continue
                # Synthesize a Gameplan at neutral, then apply drift.
                _me_gp = Gameplan(aggression=0, range_bias=0,
                                   preset_name='BALANCED')
                # Set on the sim so downstream reads see it.
                setattr(self, _gp_attr, _me_gp)

            _base_aggr = int(getattr(_me_gp, 'aggression', 0) or 0)

            if _iq >= 80:
                # Elite composure — stick to the plan. Mark drifted so
                # we don't re-evaluate every exchange for this rock.
                setattr(self, _drift_attr, True)
                continue

            # Low- or mid-IQ drift.
            if _iq < 50:
                _new_aggr = +1  # full brawler panic
            else:
                # Mid IQ 50-79: shift up by +1 (patient → neutral,
                # neutral → forward, forward stays forward — clamped).
                _new_aggr = min(+1, _base_aggr + 1)

            if _new_aggr == _base_aggr:
                setattr(self, _drift_attr, True)
                continue

            # Rebuild Gameplan with drifted aggression.
            _new_gp = Gameplan(
                aggression=_new_aggr,
                range_bias=int(getattr(_me_gp, 'range_bias', 0) or 0),
                finish_seek=int(getattr(_me_gp, 'finish_seek', 0) or 0),
                preset_name=getattr(_me_gp, 'preset_name', 'BALANCED'),
            )
            setattr(self, _gp_attr, _new_gp)
            setattr(self, _drift_attr, True)

            # Commentary hook.
            try:
                _fname = getattr(_me_attrs, 'name', 'Fighter')
                if hasattr(self.commentary, 'commentary_log'):
                    # P5-B3 rename: collision-proof phrasing.
                    self.commentary.commentary_log.append(
                        f"{_fname} discards the game plan on instinct, "
                        f"throwing bombs.")
            except Exception:
                pass

    def _init_round(self):
        """Initialize round state"""
        self.round_stats = {
            self.fighter1.fighter_id: RoundStats(),
            self.fighter2.fighter_id: RoundStats()
        }
        # P3-4e — 4-rule aggression circumstance table. Fires BEFORE
        # any exchange in this round. Byte-inert when flag is OFF.
        self._apply_aggression_rules()
        
        # Reset fighter round states (includes base stamina recovery)
        self.fighter1_state._current_round = self.current_round
        self.fighter2_state._current_round = self.current_round
        self.fighter1_state.new_round()
        self.fighter2_state.new_round()
        
        # === CORNER BONUS: Between-round recovery ===
        # Good corners help fighters recover more stamina and clear their head
        if self.corner_bonus_f1 > 0 and self.current_round > 1:
            # Bonus stamina recovery (up to +7.5 extra with max 0.5 bonus)
            bonus_stamina = 15 * self.corner_bonus_f1
            self.fighter1_state.stamina = min(100, self.fighter1_state.stamina + bonus_stamina)
            # Slight health recovery from corner work (cuts, ice, etc)
            bonus_health = 2 * self.corner_bonus_f1
            self.fighter1_state.health = min(
                100 + self.fighter1.chin * 0.5,  # Can't exceed starting health
                self.fighter1_state.health + bonus_health
            )
        
        if self.corner_bonus_f2 > 0 and self.current_round > 1:
            bonus_stamina = 15 * self.corner_bonus_f2
            self.fighter2_state.stamina = min(100, self.fighter2_state.stamina + bonus_stamina)
            bonus_health = 2 * self.corner_bonus_f2
            self.fighter2_state.health = min(
                100 + self.fighter2.chin * 0.5,
                self.fighter2_state.health + bonus_health
            )

        # Fatigue compounds through rounds — tired fighters recover
        # stamina more slowly between rounds.
        # get_cardio_recovery_penalty returns 0/1/2/4 by fatigue bucket.
        # STAMINA-LEVER2 (P3-4a): when routing ON, subtract via
        # spend_stamina so the penalty inherits DRAIN_SCALE_K × g(cardio)
        # scaling — high-cardio fighters carry pre-fight fatigue better.
        # Legacy direct-write path retained behind the toggle for the
        # identity gate (must byte-match pre-wire outcomes).
        if hasattr(self, '_fatigue_penalty_f1'):
            if LEVER2_FATIGUE_ROUTING:
                self.fighter1_state.spend_stamina(self._fatigue_penalty_f1)
                self.fighter2_state.spend_stamina(self._fatigue_penalty_f2)
            else:
                self.fighter1_state.stamina = max(0.0,
                    self.fighter1_state.stamina - self._fatigue_penalty_f1)
                self.fighter2_state.stamina = max(0.0,
                    self.fighter2_state.stamina - self._fatigue_penalty_f2)

        # Reset fight state for new round
        self.fight_state.current_round = self.current_round
        self.fight_state.exchanges_this_round = 0
        self.fight_state.position = Position.STANDING_OPEN
        self.fight_state.top_fighter_id = None
        self.fight_state.cage_controller_id = None  # NEW
        self.fight_state.front_headlock_controller_id = None  # NEW
        self.fight_state.submission_active = False
    
    def _get_fighter_and_state(self, fighter_id: str) -> Tuple[FighterAttributes, FighterState]:
        """Get fighter attributes and state by ID"""
        if fighter_id == self.fighter1.fighter_id:
            return self.fighter1, self.fighter1_state
        return self.fighter2, self.fighter2_state
    
    def _get_opponent_and_state(self, fighter_id: str) -> Tuple[FighterAttributes, FighterState]:
        """Get opponent attributes and state"""
        if fighter_id == self.fighter1.fighter_id:
            return self.fighter2, self.fighter2_state
        return self.fighter1, self.fighter1_state
    
    def _determine_initiative(self) -> str:
        """Determine which fighter acts this exchange.

        P3-3: speed contribution dampened via module-level K_SPEED_INIT
        against (speed − 50) — see the P3-3 INITIATIVE DAMPER block
        above. Momentum/position/aggression bonuses unchanged. F1 fix
        (slot-symmetric coin-flip tie-break, C16) unchanged.
        """
        _K = K_SPEED_INIT
        f1_init = _K * (self.fighter1.speed - 50) + random.randint(-10, 10)
        f2_init = _K * (self.fighter2.speed - 50) + random.randint(-10, 10)

        # Momentum bonus
        if self.fight_state.momentum_fighter_id == self.fighter1.fighter_id:
            f1_init += 5
        elif self.fight_state.momentum_fighter_id == self.fighter2.fighter_id:
            f2_init += 5

        # Position advantage
        if self.fight_state.top_fighter_id == self.fighter1.fighter_id:
            f1_init += 10
        elif self.fight_state.top_fighter_id == self.fighter2.fighter_id:
            f2_init += 10

        # GAMEPLAN-DIAL-AGGR1: aggression tilts who moves first.
        # ±2 per aggression step (kept below the momentum-feedback
        # threshold at ±3 — see gameplan_design1.md §3 tuning arc).
        # NOT IQ-gated: positioning tendency (who steps forward first)
        # is inherent to the plan, not a skill-execution matter.
        # Since damage / flash-KO payoffs are gone (see the decouple
        # in _execute_strike + pre-fight mutation in __init__),
        # initiative is the primary asymmetric-swing lever.
        if self._gameplan_f1 is not None:
            _a1 = int(getattr(self._gameplan_f1, 'aggression', 0) or 0)
            if _a1 != 0:
                f1_init += 2 * _a1
        if self._gameplan_f2 is not None:
            _a2 = int(getattr(self._gameplan_f2, 'aggression', 0) or 0)
            if _a2 != 0:
                f2_init += 2 * _a2

        # F1 fix (fight_model_v1_0 §7): tie-break is slot-symmetric coin flip.
        # RNG is consumed ONLY on exact tie — non-tie path draws nothing, so
        # every non-tie outcome is byte-identical to the pre-fix behavior.
        if f1_init == f2_init:
            return self.fighter1.fighter_id if random.random() < 0.5 else self.fighter2.fighter_id
        return self.fighter1.fighter_id if f1_init > f2_init else self.fighter2.fighter_id
    
    def _simulate_exchange(self, exchange_num: int) -> Optional[Tuple[str, str]]:
        """
        Simulate a single exchange with commentary.

        Returns (winner_id, method) if fight ends, else None.
        """
        self.fight_state.exchanges_this_round = exchange_num
        self.fight_state.total_exchanges += 1

        # P3-4e — IQ execution drift (rock-triggered plan drift). Fires
        # once per rock episode; byte-inert when flag is OFF.
        self._apply_iq_execution()

        # Track if there was meaningful ground action this exchange
        # (used to prevent referee standup during active ground fighting)
        self._ground_action_this_exchange = False
        
        # Handle active submission
        if self.fight_state.submission_active:
            self._ground_action_this_exchange = True  # Submission = activity
            return self._process_submission_exchange(exchange_num)
        
        # Determine who acts
        actor_id = self._determine_initiative()
        actor, actor_state = self._get_fighter_and_state(actor_id)
        defender, defender_state = self._get_opponent_and_state(actor_id)

        # GAMEPLAN-DIAL-AGGR1: hand the actor's gameplan to select_action
        # AND stash both fighters' gameplans on their FighterStates so
        # the strike executor + flash-KO block can read them without
        # threading extra params through the exchange machinery.
        # None stays None — SHIP1 additive contract preserved when the
        # caller (bridge, today) doesn't opt in.
        _actor_gameplan = (self._gameplan_f1
                           if actor_id == self.fighter1.fighter_id
                           else self._gameplan_f2)
        _defender_gameplan = (self._gameplan_f2
                              if actor_id == self.fighter1.fighter_id
                              else self._gameplan_f1)
        actor_state._gameplan = _actor_gameplan
        defender_state._gameplan = _defender_gameplan

        # Select action
        action_type, action_data = select_action(
            actor, defender, self.fight_state, actor_state,
            gameplan=_actor_gameplan,
        )

        # ── Sambo chain — force immediate sub attempt ─────
        # WINDOW: sambo_chain [CONSUME] — see window_registry.WINDOW_TABLE
        # When sambo set _sambo_chain on last exchange, the
        # NEXT exchange auto-routes into a position-appropriate
        # submission attempt before guard recovery fires.
        if getattr(actor_state, '_sambo_chain', False):
            actor_state._sambo_chain = False
            _pos = self.fight_state.position
            _forced_sub = None
            if _pos == Position.BACK_MOUNT:
                _forced_sub = SubmissionType.REAR_NAKED_CHOKE
            elif _pos == Position.MOUNT:
                _forced_sub = SubmissionType.ARMBAR
            elif _pos == Position.SIDE_CONTROL_TOP:
                _forced_sub = SubmissionType.KIMURA
            if _forced_sub is not None:
                action_type = "submission"
                action_data = _forced_sub
                _win(self, "sambo_chain", "fire",
                     actor_name=actor.name, target_name=defender.name,
                     exchange_num=exchange_num,
                     extra={"forced_sub": _forced_sub.value})

        # Execute action
        if action_type == "strike":
            return self._execute_strike(
                actor, defender, actor_state, defender_state,
                action_data, exchange_num
            )
        elif action_type == "grappling":
            return self._execute_grappling(
                actor, defender, actor_state, defender_state,
                action_data, exchange_num
            )
        elif action_type == "submission":
            self._ground_action_this_exchange = True  # Submission attempt = activity
            return self._execute_submission_attempt(
                actor, defender, actor_state, defender_state,
                action_data, exchange_num
            )
        
        return None
    
    def _execute_strike(
        self,
        attacker: FighterAttributes,
        defender: FighterAttributes,
        attacker_state: FighterState,
        defender_state: FighterState,
        strike: StrikeType,
        exchange_num: int
    ) -> Optional[Tuple[str, str]]:
        """Execute a strike and generate commentary"""
        # ── Adrenaline surge window decrement ─────────────
        # WINDOW: adrenaline_surge [DECREMENT] — see registry.
        # Survived-the-rock window: 3-exchange momentum burst,
        # decays back to 50 when the window closes.
        if getattr(attacker_state, '_surge_exchanges', 0) > 0:
            attacker_state._surge_exchanges -= 1
            if attacker_state._surge_exchanges == 0:
                attacker_state.momentum = max(
                    50, attacker_state.momentum - 25)
                _win(self, "adrenaline_surge", "expire",
                     actor_name=attacker.name,
                     exchange_num=exchange_num)

        # ── Sprawl counter window decrement ───────────────
        # WINDOW: sprawl_counter_momentum [DECREMENT] — see registry.
        # Sprawl-and-brawl just defended a takedown; brief
        # momentum boost on the counter strike.
        # NOTE: Stage 2c adds a DAMAGE-side consumer (sprawl_punish
        # window) that piggybacks the same counter — read post-CSS.
        if getattr(attacker_state, '_sprawl_counter', 0) > 0:
            attacker_state._sprawl_counter -= 1
            attacker_state.momentum = min(
                100, attacker_state.momentum + 20)

        # ── Counter Striker window — apply ───────────────
        # WINDOW: counter_striker [CONSUME] — see registry.
        # fight_iq = timing quality; speed = execution quality.
        # Both needed for elite counter striking.
        _counter_mult = 1.0
        if getattr(attacker_state, '_counter_window', 0) > 0:
            attacker_state._counter_window = 0
            _iq = getattr(attacker, 'fight_iq', 70)
            _spd = getattr(attacker, 'speed', 70)
            _iq_mult = (
                1.6 if _iq >= 85 else
                1.45 if _iq >= 75 else
                1.3)
            _spd_mod = (
                1.0 if _spd >= 75 else
                0.90 if _spd >= 65 else
                0.80)
            _counter_mult = _iq_mult * _spd_mod
            _win(self, "counter_striker", "consume",
                 actor_name=attacker.name, target_name=defender.name,
                 exchange_num=exchange_num,
                 extra={"mult": _counter_mult})

        # ── Brawler counter — consume pending power ──────
        # WINDOW: brawler_walkthrough [CONSUME] — see registry.
        # Brawler just walked through a head strike; the
        # return shot carries extra power.
        _brawler_mult = getattr(
            attacker_state, '_brawler_counter', 1.0)
        if _brawler_mult > 1.0:
            attacker_state._brawler_counter = 1.0
            _win(self, "brawler_walkthrough", "consume",
                 actor_name=attacker.name, target_name=defender.name,
                 exchange_num=exchange_num,
                 extra={"mult": _brawler_mult})

        # Calculate success
        landed, was_counter = calculate_strike_success(
            attacker, defender, strike,
            attacker_state, defender_state, self.fight_state
        )
        
        damage = 0.0
        target_area = "head"
        caused_knockdown = False
        caused_rock = False

        if not landed:
            # ── Fight IQ: read and react ───────────────────
            # Any fighter can counter but IQ determines how
            # reliably they recognize the opening. Counter
            # strikers always set the window; others gate on
            # fight_iq tiers.
            _def_style_cw = str(getattr(
                defender.fighting_style, 'name', '')
                or defender.fighting_style or '').upper()
            _def_iq = getattr(defender, 'fight_iq', 70)
            _counter_set = False
            if 'COUNTER' in _def_style_cw:
                _counter_set = True
            elif _def_iq >= 85:
                _counter_set = random.random() < 0.45
            elif _def_iq >= 75:
                _counter_set = random.random() < 0.25
            elif _def_iq >= 65:
                _counter_set = random.random() < 0.10
            if _counter_set:
                defender_state._counter_window = 1
                # WINDOW: counter_striker [WRITE] — see registry.
                _win(self, "counter_striker", "write",
                     actor_name=defender.name,
                     target_name=attacker.name,
                     exchange_num=exchange_num)

        if landed:
            # GNP-DAMAGE-BUFF1: flag applies only when this attacker is
            # the top fighter in a DOMINANT position — GnP from mount
            # / side-control / back-mount / etc. Passed to
            # calculate_strike_damage so the amplifier composes with
            # every other damage modifier BEFORE the config damage_multiplier.
            _is_dominant_top = (
                self.fight_state.position in DOMINANT_POSITIONS
                and self.fight_state.top_fighter_id == attacker.fighter_id
            )

            # Calculate damage
            damage, target_area = calculate_strike_damage(
                attacker, defender, strike,
                attacker_state, defender_state, was_counter,
                is_dominant_position=_is_dominant_top,
            )

            # STAGE 0d — read damage_multiplier from config, not from a
            # module const. The atomic config invariant governs this value
            # (see fight_engine.FightConfig docstring). For live-play,
            # config.damage_multiplier is 0.48 (LIVE_PLAY contract, passed
            # explicitly by the bridge). For FI-no-config callers it's 0.48
            # (FI_FALLBACK, passed explicitly by the fallback constructors
            # below). Byte-identical to the pre-0d FI_DAMAGE_MULTIPLIER=0.48.
            damage = damage * self.config.damage_multiplier

            # P3-4b Stage 2b — heat damage mult (ported from
            # fe:4335-4338). Applied inline instead of via
            # config.replace to preserve the atomic config
            # invariant assertion (see __init__ block). Gated by
            # inequality so heat_level=0 is exactly a no-op — the
            # branch itself does not execute, guaranteeing
            # byte-identity with pre-wire on the no-op gate.
            if self._heat_damage_mult != 1.0:
                damage *= self._heat_damage_mult

            # ── Strength KO amplification ─────────────────
            # Hard hitters punch through defense more.
            # Ngannou effect — str 70 = 1.0x, str 90 = 1.06x.
            if target_area == 'head':
                _str = getattr(attacker, 'strength', 70)
                _str_mod = 1.0 + max(0, _str - 70) * 0.003
                damage *= _str_mod

            # ── Muay Thai knee amplification ───────────────
            # Knee_head and knee_body bypass guard differently
            # from punches in clinch.
            _sv = strike.value if hasattr(
                strike, 'value') else str(strike)
            _att_style = str(getattr(
                attacker.fighting_style, 'name', '')
                or attacker.fighting_style or '').upper()
            if 'MUAY_THAI' in _att_style:
                if _sv == 'knee_head':
                    damage *= 1.30 * 1.10
                elif _sv in ('knee_body', 'knee_strike'):
                    damage *= 1.30

            # ── Counter Striker damage multiplier ──────────
            if _counter_mult > 1.0:
                damage *= _counter_mult

            # ── Brawler counter damage multiplier ──────────
            if _brawler_mult > 1.0:
                damage *= _brawler_mult

            # ── Karate patience power bonus ────────────────
            # WINDOW: karate_patience [CONSUME] — see registry.
            if (getattr(attacker_state,
                        '_karate_patience', False)
                    and target_area == 'head'):
                damage *= 1.40
                attacker_state._karate_patience = False
                _win(self, "karate_patience", "consume",
                     actor_name=attacker.name,
                     target_name=defender.name,
                     exchange_num=exchange_num)

            # P3-4b Stage 2c — SPRAWL-PUNISH damage consumer.
            # WINDOW: sprawl_punish_attack [CONSUME] (new). Reuses
            # the existing _sprawl_counter state written at
            # _execute_grappling (~:1444-1451). When flag OFF the
            # branch does not execute → byte-identical to Stage 1.
            # When ON, sprawl-and-brawl fighter's strike gains a
            # modest damage bump while their counter is live.
            # Position: after karate patience, before point-fighter
            # movement — same style-mult tier.
            if (_wreg.FI_SPRAWL_PUNISH_ENABLED
                    and getattr(attacker_state,
                                '_sprawl_counter', 0) > 0):
                damage *= _SPRAWL_PUNISH_MULT
                _win(self, "sprawl_punish_attack", "consume",
                     actor_name=attacker.name,
                     target_name=defender.name,
                     exchange_num=exchange_num,
                     extra={"mult": _SPRAWL_PUNISH_MULT})

            # ── Point Fighter off the line — defender ──────
            # WINDOW: point_fighter_movement [CONSUME] — see registry.
            # Defender moving on angles takes reduced damage.
            if getattr(defender_state,
                       '_movement_window', 0) > 0:
                defender_state._movement_window -= 1
                damage *= 0.80
                _win(self, "point_fighter_movement", "consume",
                     actor_name=defender.name,
                     target_name=attacker.name,
                     exchange_num=exchange_num)

            # ── Brawler walk-through — defender rolls with it ──
            # WINDOW: brawler_walkthrough [WRITE] — see registry.
            _def_brawl_style = str(getattr(
                defender.fighting_style, 'name', '')
                or defender.fighting_style or '').upper()
            if ('BRAWLER' in _def_brawl_style
                    and target_area == 'head'):
                _b_chin = getattr(defender, 'chin', 70)
                _b_chance = (
                    0.25 if _b_chin >= 80 else
                    0.18 if _b_chin >= 70 else
                    0.10)
                if random.random() < _b_chance:
                    damage *= 0.75
                    _b_power = (
                        1.4 if _b_chin >= 80 else
                        1.3 if _b_chin >= 70 else
                        1.2)
                    defender_state._brawler_counter = _b_power
                    _win(self, "brawler_walkthrough", "write",
                         actor_name=defender.name,
                         target_name=attacker.name,
                         exchange_num=exchange_num,
                         extra={"chin": _b_chin, "power": _b_power})

            # ── Point Fighter — set movement window on land ──
            # WINDOW: point_fighter_movement [WRITE] — see registry.
            _att_style_pf = str(getattr(
                attacker.fighting_style, 'name', '')
                or attacker.fighting_style or '').upper()
            if 'POINT' in _att_style_pf:
                attacker_state._movement_window = 2
                _win(self, "point_fighter_movement", "write",
                     actor_name=attacker.name,
                     target_name=defender.name,
                     exchange_num=exchange_num)

            # Apply damage
            # KO-BUILD1 STEP A — pass striker power and defender-on-feet
            # as arguments (not attributes, not module slots). apply_damage
            # ignores them at neutral dial values; no behavior change.
            _sp_arg = int(getattr(attacker, 'power', 70) or 70)
            _onf_arg = (self.fight_state.position in STANDING_POSITIONS
                         or self.fight_state.position in CLINCH_POSITIONS)
            caused_knockdown, is_finish = defender_state.apply_damage(
                damage, target_area,
                striker_power=_sp_arg,
                on_feet=_onf_arg,
            )

            # P5-C GROUP A P6 — BOMB CHANNEL (Van-ruled mechanism
            # exception, 2026-09-05). Wires the previously-buried
            # STRIKE_PROPERTIES slot 1 (`ko_chance`) as a per-strike
            # KO probability. On success: apply raw base_damage
            # (un-scaled by damage_multiplier — bombs are tail events
            # immune to the grinding-damage economy) through the
            # EXISTING KD → chin-resist → check_stoppage machinery.
            # Chin gets its vote (via apply_damage's amount>=12 KD
            # roll modulated by chin_kd_mult). Default
            # KO_CHANCE_SCALE=0.0 → p_bomb=0 → byte-inert (channel OFF).
            # KO_CHANCE_SCALE read via module attr (import fight_engine
            # as _fe_mod) at call time so a runtime rebind on the
            # module (like the P6 harness does) propagates. Bare
            # `from fight_engine import KO_CHANCE_SCALE` would
            # capture the value at import time and never see later
            # sweeps — same import-cache lesson as STRIKE-SKILL-DMG1.
            import fight_engine as _fe_mod
            _ko_scale = float(getattr(_fe_mod, 'KO_CHANCE_SCALE', 0.0))
            if _ko_scale > 0 and target_area == "head" and not is_finish:
                _props = STRIKE_PROPERTIES.get(strike,
                                                (5, 0.02, 4, "head"))
                _ko_chance_val = float(_props[1])
                if _ko_chance_val > 0:
                    _power = int(getattr(attacker, 'power', 70) or 70)
                    _power_scale = max(0.5, min(1.5, _power / 70.0))
                    _p_bomb = _ko_chance_val * _ko_scale * _power_scale
                    if random.random() < _p_bomb:
                        _bomb_amt = float(_props[0])  # raw base_damage
                        # KO-BUILD1 STEP A — bomb-channel call passes the
                        # same arguments as the main damage site above.
                        _bkd, _bfin = defender_state.apply_damage(
                            _bomb_amt, "head",
                            striker_power=_sp_arg,
                            on_feet=_onf_arg,
                        )
                        if _bkd:
                            caused_knockdown = True
                        if _bfin:
                            is_finish = True

            # P3-4b Stage 2a — CUT WRITER, port of fe:3625-3634.
            # WINDOW: elbow_cut_writer [WRITE] (new). Fires on
            # elbow-family head strike when the flag is ON. Position
            # matches fe: after apply_damage, before body-shot
            # stamina drain. Consumer: between-round doctor-cut
            # check at _simulate_round's stoppage block (Stage 2a
            # sibling edit). When flag OFF the branch does not
            # execute → no random.random() consumed → byte-identical
            # to Stage 1.
            if _wreg.FI_CUT_WRITER_ENABLED and target_area == "head":
                _st_val = (strike.value if hasattr(strike, 'value')
                           else str(strike))
                if _st_val in _CUT_ELBOW_STRIKES:
                    _cut_chance = _CUT_BASE_CHANCE + (
                        getattr(attacker, 'strength', 70)
                        / _CUT_STR_DIV)
                    if random.random() < _cut_chance:
                        defender_state.damage.cuts += 1
                        _win(self, "elbow_cut_writer", "write",
                             actor_name=attacker.name,
                             target_name=defender.name,
                             exchange_num=exchange_num,
                             extra={"strike": _st_val,
                                    "cuts_now": defender_state.damage.cuts})

            # ── Body shot stamina drain ───────────────
            # Body work steals the opponent's breath.
            # Strategically pays off in later rounds.
            if target_area == 'body':
                defender_state.spend_stamina(damage * 0.4)

            # ── Clinch body accumulation ───────────────
            # Repeated body work in clinch forces stoppages.
            # Muay Thai specialty.
            _in_clinch_pos = (
                self.fight_state.position
                in CLINCH_POSITIONS)
            if target_area == 'body' and _in_clinch_pos:
                # P5-A: clinch-body accumulator KEPT as passive state
                # (future damage-input candidate); the stoppage-roll
                # branch that lived here has been REPLACED by the
                # central `check_stoppage()` call below the stats
                # update. Label "TKO (Body Shots)" is now emitted by
                # the naming table when the ONE CHECK fires with
                # target_area='body' and position in clinch.
                _prev_cb = getattr(
                    defender_state, '_clinch_body_acc', 0)
                _cb_rate = (
                    1.4 if 'MUAY_THAI' in _att_style
                    else 1.0)
                defender_state._clinch_body_acc = (
                    _prev_cb + damage * _cb_rate)
            if self.fight_state.position not in CLINCH_POSITIONS:
                defender_state._clinch_body_acc = 0

            # ── Knockdown stamina tax ─────────────────
            # Standing back up after a KD is exhausting —
            # fighters are visibly slower after the canvas.
            if caused_knockdown:
                defender_state.spend_stamina(8)

            # ── GnP accumulation — dominant-position TKO ──
            _gnp_pos_check = str(getattr(
                self.fight_state, 'position', '')).upper()
            _in_gnp_pos = any(p in _gnp_pos_check
                for p in ('MOUNT', 'BACK_MOUNT',
                          'SIDE_CONTROL'))
            _att_gnp_style = str(getattr(
                attacker.fighting_style, 'name', '')
                or attacker.fighting_style or '').upper()
            _is_gnp = 'GROUND' in _att_gnp_style
            if (not is_finish
                    and _in_gnp_pos
                    and target_area == 'head'):
                # P5-A: GnP accumulator KEPT as passive state
                # (future damage-input candidate); the stoppage-roll
                # branch that lived here has been REPLACED by the
                # central `check_stoppage()` call below the stats
                # update. Label "TKO (Ground and Pound)" is emitted
                # by the naming table when the ONE CHECK fires with
                # attacker_is_top=True and position in dominant.
                _rate = 1.2 if _is_gnp else 1.0
                if 'MOUNT' in _gnp_pos_check:
                    _rate *= 1.1
                _prev_gnp = getattr(
                    defender_state, '_gnp_accumulation', 0)
                defender_state._gnp_accumulation = (
                    _prev_gnp + damage * _rate)
            if self.fight_state.position in STANDING_POSITIONS:
                defender_state._gnp_accumulation = 0

            # ── Leg kick TKO — accumulated leg damage ──────
            # P5-A CARVE-OUT (D12): leg-kick keeps its private dial,
            # ~1% target of fights. Reads FINISH_LEG_KICK_ACCUM_THRESHOLD
            # (was hardcoded 6). Not routed through check_stoppage —
            # structural finish path for leg damage that health-line
            # never touches.
            if (not is_finish and target_area == "legs"
                    and defender_state.damage.is_compromised_legs):
                _leg_tko_chance = min(0.15,
                    (defender_state.damage.leg_kicks_absorbed
                     - FINISH_LEG_KICK_ACCUM_THRESHOLD) * 0.02)
                if defender_state.stamina < 50:
                    _leg_tko_chance *= 1.4
                if random.random() < _leg_tko_chance:
                    is_finish = True
                    method = "TKO (Leg Kicks)"
                    self._log_finish(attacker.fighter_id,
                                     method, exchange_num)
                    return (attacker.fighter_id, method)

            # ── Rocked-shots counter (feeds check_stoppage context) ──
            # P5-A: the ROLL that lived here (F4 ref-stoppage per
            # census) has been REPLACED by the central check_stoppage()
            # call below. Keep the counter increment so
            # `rocked_unanswered` context is available for the ONE
            # CHECK. Label "TKO (Referee Stoppage)" is emitted by the
            # naming table when the defender is rocked and this counter
            # >= 2.
            if (not is_finish
                    and defender_state.is_rocked
                    and target_area == "head"):
                if not hasattr(defender_state, '_rocked_shots'):
                    defender_state._rocked_shots = 0
                defender_state._rocked_shots += 1

            # ── Rocked fighter in standup — grappler exploits ──
            if (not is_finish
                    and defender_state.is_rocked
                    and target_area == "head"
                    and self.fight_state.position in STANDING_POSITIONS):
                # Scenario A: wrestler shoots
                if attacker.takedowns >= 68:
                    _shoot = min(0.18,
                        (attacker.takedowns - 60) * 0.006)
                    _shoot *= max(0.8,
                        1 + (attacker.takedowns
                             - defender.takedown_defense) / 150)
                    if random.random() < _shoot:
                        self.fight_state.position = (
                            Position.BACK_MOUNT
                            if random.random() < 0.55
                            else Position.MOUNT
                        )
                        self.fight_state.top_fighter_id = (
                            attacker.fighter_id)
                # Scenario B: submission specialist takes back
                elif (attacker.submissions >= 65
                        and getattr(defender_state, '_rocked_shots', 0) >= 2):
                    _back = min(0.12,
                        (attacker.submissions - 60) * 0.004)
                    if random.random() < _back:
                        self.fight_state.position = Position.STANDING_BACK
                        self.fight_state.top_fighter_id = (
                            attacker.fighter_id)

            # === P5-A FINISH MODEL — REPLACEMENT ===
            # The V7 FLASH-KO, TKO GnP, and TKO Standing stoppage
            # rolls that lived here are RETIRED. Health-under-line +
            # one smooth curve now decides all in-exchange stoppages
            # via check_stoppage(). See P5-A census.md for the mapping
            # (F5/F6/F7 all → central check). Constants FLASH_KO_*,
            # TKO_GNP_*, TKO_STANDING_* are documented-superseded
            # (kept as imports for provenance grep, no longer read).

            # Mark ground action if strike landed on the ground
            # (prevents referee standup during active GNP)
            if (self.fight_state.position not in STANDING_POSITIONS and
                self.fight_state.position not in CLINCH_POSITIONS):
                self._ground_action_this_exchange = True

            # Update stats
            stats = self.round_stats[attacker.fighter_id]
            stats.significant_strikes_attempted += 1
            stats.significant_strikes_landed += 1
            stats.damage_dealt += damage

            if target_area == "head":
                stats.head_strikes_landed += 1
            elif target_area == "body":
                stats.body_strikes_landed += 1
            elif target_area == "legs":
                stats.leg_strikes_landed += 1

            # NOTE: rocked/knockdown is already handled inside FighterState.apply_damage()
            # in fight_engine.py — no duplicate check needed here.

            # --- P5-A THE ONE CHECK -----------------------------
            # One central call replaces F5/F6/F7 (flash-KO, TKO GnP,
            # TKO Standing) plus F1/F2/F4 (clinch-body / GnP-accum /
            # ref-stoppage rolls that lived above). Also catches the
            # apply_damage → health<=0 KO path via specialty labels.
            _unanswered_streak = getattr(defender_state, '_rocked_shots', 0)
            _pos_str = str(getattr(self.fight_state, 'position', ''))
            # P5-C GROUP A P4a — guard-damp wiring repair (Van ruled).
            # `safe_in_guard` was declared in check_stoppage's context
            # contract at fe:754 but never passed by ANY caller — the
            # dial was DEAD by caller omission (probe measured 0 fires
            # in 9,935 checks across 400 fights). Bug-fix repair:
            # derive from fight_state.position + defender-is-bottom.
            _pos_lower = _pos_str.lower()
            _defender_on_bottom = (
                self.fight_state.top_fighter_id != defender.fighter_id
            )
            _safe_in_guard = _defender_on_bottom and any(
                g in _pos_lower for g in
                ('guard_bottom', 'full_guard_bottom',
                 'closed_guard_bottom', 'half_guard_bottom',
                 'butterfly_guard_bottom', 'rubber_guard_bottom')
            )
            _ctx = {
                'is_between_round': False,
                'current_round': self.current_round,
                'attacker_is_top': (
                    self.fight_state.top_fighter_id == attacker.fighter_id),
                'position': _pos_str,
                'target_area': target_area,
                'strike_value': (
                    strike.value if hasattr(strike, 'value') else str(strike)),
                'rocked_unanswered': (
                    defender_state.is_rocked and _unanswered_streak >= 1),
                'unanswered_streak': _unanswered_streak,
                'safe_in_guard': _safe_in_guard,
                # P7a KO NAMING AMENDMENT wire (Van ruled 2026-09-05,
                # C45). caused_knockdown is True if the normal apply
                # above OR the P6 bomb-wire's extra apply set it —
                # either KD source promotes the in-exchange stoppage
                # label to KO family. Pure classification.
                'finish_had_kd_this_exchange': bool(caused_knockdown),
            }
            _stop = check_stoppage(defender_state, defender, _ctx)
            if _stop is not None:
                method = _stop
                self._log_finish(attacker.fighter_id, method, exchange_num)
                return (attacker.fighter_id, method)

            # Rare fallthrough: apply_damage's internal body-cumulative
            # TKO branch set is_finish without dropping health under
            # the critical line (F0 second trigger; ~65+ body damage).
            # Route through a generic TKO label so the naming table's
            # reachability rules still hold.
            if is_finish:
                method = "TKO (Body Shot)" if target_area == "body" else "TKO"
                self._log_finish(attacker.fighter_id, method, exchange_num)
                return (attacker.fighter_id, method)
            
            # Handle knockdown
            if caused_knockdown:
                stats.knockdowns += 1
                # fi:1240 fix (fight_model_v1_0 §7): apply_damage at
                # fe:616 already incremented defender_state.knockdowns_this_round
                # and .knockdowns_total for the head-damage KD path. Duplicate
                # increments here inflated 10-8/10-7 shares in score_round.
                self.fight_state.position = Position.KNOCKDOWN_STANDING
                self.fight_state.top_fighter_id = attacker.fighter_id
                
                # Log knockdown
                self.commentary.log_event(
                    action_type=ActionType.KNOCKDOWN,
                    actor=attacker.name,
                    target=defender.name,
                    action=strike.value,
                    success=True,
                    damage=damage,
                    exchange_num=exchange_num
                )
        else:
            # Miss - update attempt
            self.round_stats[attacker.fighter_id].significant_strikes_attempted += 1
        
        # Log strike (if not already logged as knockdown)
        if not caused_knockdown:
            action_type = strike_to_action_type(strike)
            # Determine if this is a ground strike for commentary
            is_ground_strike = (
                self.fight_state.position not in STANDING_POSITIONS and
                self.fight_state.position not in CLINCH_POSITIONS
            )
            self.commentary.log_event(
                action_type=action_type,
                actor=attacker.name,
                target=defender.name,
                action=strike.value,
                success=landed,
                damage=damage if landed else 0.0,
                exchange_num=exchange_num,
                is_ground=is_ground_strike,
                target_health=defender_state.health if landed else None,
                position=self.fight_state.position.value
            )
        
        # Spend stamina
        props = STRIKE_PROPERTIES.get(strike, (5, 0.02, 4, "head"))
        _stamina_cost = float(props[2])
        # GAMEPLAN-DIAL-AGGR1 + P5-B4 D19: forward aggression drains
        # stamina faster (higher output pace), patient conserves.
        # IQ-gated via dial_execution: elite cardio-aware fighters
        # execute the pace target; dim fighters slip toward their
        # default. None / neutral aggression → no-op. D19 formalized
        # the magnitudes to named constants and adopts Van's
        # asymmetric provisional: +15% forward vs -10% patient (was
        # symmetric ±0.15). Speed no longer implicitly carries an
        # intentional-pace cost — the intentional cost routes here.
        _att_gp_s = getattr(attacker_state, '_gameplan', None)
        if _att_gp_s is not None:
            _att_agg_s = int(getattr(_att_gp_s, 'aggression', 0) or 0)
            if _att_agg_s > 0:
                _exec_s = dial_execution(attacker, attacker_state)
                _stamina_cost *= (
                    1.0 + AGGRESSION_DRAIN_SCALE_FWD * _att_agg_s * _exec_s)
            elif _att_agg_s < 0:
                _exec_s = dial_execution(attacker, attacker_state)
                _stamina_cost *= (
                    1.0 - AGGRESSION_DRAIN_SCALE_PATIENT * abs(_att_agg_s) * _exec_s)
        attacker_state.spend_stamina(_stamina_cost)

        # Update momentum
        if landed and damage > 8:
            self.fight_state.momentum_fighter_id = attacker.fighter_id
            attacker_state.momentum = min(100, attacker_state.momentum + 10)
            defender_state.momentum = max(0, defender_state.momentum - 10)
        
        return None
    
    def _execute_grappling(
        self,
        attacker: FighterAttributes,
        defender: FighterAttributes,
        attacker_state: FighterState,
        defender_state: FighterState,
        action: GrapplingAction,
        exchange_num: int
    ) -> Optional[Tuple[str, str]]:
        """Execute a grappling action and generate commentary"""
        # Calculate success
        success = calculate_grappling_success(
            attacker, defender, action,
            attacker_state, defender_state, self.fight_state
        )
        
        old_position = self.fight_state.position
        new_position = None
        
        if success:
            # Apply position change
            new_position = apply_position_change(
                self.fight_state, action, attacker.fighter_id, True
            )
            
            # Mark ground action for successful grappling
            # (prevents referee standup during active wrestling/BJJ)
            if new_position and new_position not in STANDING_POSITIONS:
                self._ground_action_this_exchange = True
            
            # Update stats for takedowns
            takedown_actions = {
                GrapplingAction.SINGLE_LEG, GrapplingAction.DOUBLE_LEG,
                GrapplingAction.BODY_LOCK_TAKEDOWN, GrapplingAction.HIP_TOSS,
                GrapplingAction.TRIP, GrapplingAction.SLAM, GrapplingAction.SUPLEX
            }
            
            if action in takedown_actions:
                self.round_stats[attacker.fighter_id].takedowns_attempted += 1
                self.round_stats[attacker.fighter_id].takedowns_landed += 1

                # ── Takedown impact stamina drain ─────
                # Scramble, impact, position recovery —
                # the defender's gas tank takes a hit.
                defender_state.spend_stamina(8)

                # Slam damage
                if action == GrapplingAction.SLAM:
                    slam_damage = 5 + attacker.strength * 0.1
                    defender_state.apply_damage(slam_damage, "body")

                # ── Sambo/Judo throw-to-position routing ──
                # fight_iq + takedowns determines landing.
                # Elite skill = almost always back mount.
                _throw_style = str(getattr(
                    attacker.fighting_style, 'name', '')
                    or attacker.fighting_style or '').upper()
                _is_sambo = 'SAMBO' in _throw_style
                _is_judo = 'JUDO' in _throw_style
                if _is_sambo or _is_judo:
                    _td = getattr(attacker, 'takedowns', 70)
                    _iq = getattr(attacker, 'fight_iq', 70)
                    _pos_skill = (
                        _td * 0.6 + _iq * 0.4) / 100
                    if _is_judo:
                        _back_mount_pct = min(0.88,
                            0.70 + (_pos_skill - 0.70) * 0.60)
                        _side_ctrl_pct = min(0.10,
                            0.20 - (_pos_skill - 0.70) * 0.30)
                    else:
                        _back_mount_pct = min(0.82,
                            0.60 + (_pos_skill - 0.65) * 0.55)
                        _side_ctrl_pct = 0.30
                    _r = random.random()
                    if _r < _back_mount_pct:
                        new_pos = Position.BACK_MOUNT
                    elif _r < _back_mount_pct + _side_ctrl_pct:
                        new_pos = Position.SIDE_CONTROL_TOP
                    else:
                        new_pos = Position.FULL_GUARD_TOP
                    self.fight_state.position = new_pos
                    self.fight_state.top_fighter_id = (
                        attacker.fighter_id)
                    new_position = new_pos

                    # ── Sambo immediate sub chain ─────────
                    # Sambo chains takedown directly into sub.
                    if (_is_sambo
                            and getattr(attacker,
                                'submissions', 0) >= 65):
                        _chain_chance = (
                            0.35 if _td >= 85 and _iq >= 75
                            else 0.25 if _td >= 80
                            else 0.22 if _td >= 75
                            else 0.12)
                        if random.random() < _chain_chance:
                            attacker_state._sambo_chain = True
        else:
            # Failed attempt
            if action in {GrapplingAction.SINGLE_LEG, GrapplingAction.DOUBLE_LEG}:
                self.round_stats[attacker.fighter_id].takedowns_attempted += 1
                # ── Counter off the sprawl ────────────────
                # Sprawl-and-brawl fighters get a brief counter
                # window after successfully defending a takedown.
                _s_style = str(getattr(
                    defender.fighting_style, 'name', '')
                    or defender.fighting_style or '')
                if 'SPRAWL' in _s_style.upper():
                    defender_state._sprawl_counter = 2
        
        # Log grappling action with new position if applicable
        action_type = grappling_to_action_type(action)
        position_str = new_position.value if new_position else None
        self.commentary.log_event(
            action_type=action_type,
            actor=attacker.name,
            target=defender.name,
            action=action.value,
            success=success,
            damage=0.0,
            exchange_num=exchange_num,
            new_position=position_str
        )
        
        # Spend stamina (grappling is tiring)
        attacker_state.spend_stamina(5)
        if not success:
            attacker_state.spend_stamina(3)  # Extra cost for failed attempt

        # Update control time
        if success and new_position in DOMINANT_POSITIONS:
            self.round_stats[attacker.fighter_id].control_time += 1.0

        # Bug V — any grappling resolved on the ground counts as
        # activity (success or fail). Was: only success+position-change
        # flagged. Caused referee standup during active defensive
        # grappling and maintained dominant control.
        if self.fight_state.position not in STANDING_POSITIONS:
            self._ground_action_this_exchange = True

        return None

    def _execute_submission_attempt(
        self,
        attacker: FighterAttributes,
        defender: FighterAttributes,
        attacker_state: FighterState,
        defender_state: FighterState,
        submission: SubmissionType,
        exchange_num: int
    ) -> Optional[Tuple[str, str]]:
        """Execute a submission attempt"""
        # Attempt submission
        locked_in, finished, progress = attempt_submission(
            attacker, defender, submission,
            attacker_state, defender_state, self.fight_state
        )

        self.round_stats[attacker.fighter_id].submission_attempts += 1

        # Bug V — submission attempts are always activity, even when
        # they don't lock in. Was: only active submission flagged.
        self._ground_action_this_exchange = True
        
        if locked_in:
            # Start submission sequence
            self.fight_state.submission_active = True
            self.fight_state.submission_type = submission
            self.fight_state.submission_attacker_id = attacker.fighter_id
            self.fight_state.submission_progress = progress
            
            # Log attempt
            self.commentary.log_event(
                action_type=ActionType.SUBMISSION,
                actor=attacker.name,
                target=defender.name,
                action=submission.value,
                success=True,
                exchange_num=exchange_num
            )
            
            if finished:
                self._log_finish(attacker.fighter_id, f"Submission ({submission.value})", exchange_num)
                return (attacker.fighter_id, "Submission", submission.value)
        else:
            # Failed to lock in
            self.commentary.log_event(
                action_type=ActionType.SUBMISSION,
                actor=attacker.name,
                target=defender.name,
                action=submission.value,
                success=False,
                exchange_num=exchange_num
            )
        
        attacker_state.spend_stamina(6)
        
        return None
    
    def _process_submission_exchange(self, exchange_num: int) -> Optional[Tuple[str, str]]:
        """Process an exchange during active submission.

        P3-4c §5a: process_submission_progress returns
        (escaped, finished, finish_kind). finish_kind ∈
        {"tap", "sleep", "stoppage", None}. Method string is chosen
        by kind:
          - tap      → "Submission (<sub_name>)"            [as before]
          - sleep    → "Technical Submission (<sub_name>)"  [choke, never tapped]
          - stoppage → "Technical Submission (<sub_name>)"  [joint_lock past refusal]
        Van 2026-11-12 + 2026-11-17: joint-lock past refusal is a
        technical submission — no guaranteed-injury hook; injuries come
        only from the normal post-fight roll.
        """
        attacker_id = self.fight_state.submission_attacker_id
        attacker, attacker_state = self._get_fighter_and_state(attacker_id)
        defender, defender_state = self._get_opponent_and_state(attacker_id)

        escaped, finished, finish_kind = process_submission_progress(
            attacker, defender,
            attacker_state, defender_state,
            self.fight_state, self.config
        )

        if finished:
            sub_name = self.fight_state.submission_type.value
            if finish_kind in ("sleep", "stoppage"):
                method_str = f"Technical Submission ({sub_name})"
            else:  # "tap" or None → default tap
                method_str = f"Submission ({sub_name})"
            self._log_finish(attacker_id, method_str, exchange_num)
            # Return the ENRICHED method_str so _build_finish_result
            # sees the sleep/stoppage distinction (unpacked at fi:2135).
            # Was: hardcoded "Submission" (loss of finish_kind detail).
            return (attacker_id, method_str, sub_name)
        
        if escaped:
            # ── Capture drama context BEFORE clearing state ──────
            _sub_type = self.fight_state.submission_type
            _sub_name = (_sub_type.value if _sub_type
                         else 'submission')
            _progress = self.fight_state.submission_progress or 0.0
            _finish_threshold = (
                self.config.submission_progress_to_finish or 70.0)
            _progress_pct = (_progress / _finish_threshold
                             if _finish_threshold else 0.0)

            # Tier the escape by how close to finish it was.
            # 0.85+ = near-tap escape (Sandman moment),
            # 0.55+ = got tight,
            # else  = flat deflection.
            if _progress_pct >= 0.85:
                _stage = "escape_dramatic"
            elif _progress_pct >= 0.55:
                _stage = "escape_tight"
            else:
                _stage = "escape"

            # Get formatted commentary direct from generator so the
            # custom stage routes to the right pool. Append to log
            # manually since log_event's routing doesn't know about
            # stage-tiered escapes.
            # Templates use {actor}=submission attempter, {target}=the
            # one defending/escaping ("{target} defends ... brilliantly").
            # Pass attacker.name as actor and defender.name as target so
            # the commentary names the right fighter as the escaper.
            try:
                _escape_text = self.commentary.generate_submission_commentary(
                    actor=attacker.name,
                    target=defender.name,
                    move=_sub_name,
                    stage=_stage,
                )
                if _escape_text:
                    self.commentary.commentary_log.append(_escape_text)
            except Exception:
                pass

            # Log event for stats / event_log. log_event routes ESCAPE
            # through generate_position_commentary, whose ESCAPE_TEMPLATES
            # use {actor} for the escaper — so pass defender.name (the
            # one who got out) as actor here. action="escape" (not
            # "escape_<sub>") so the routing matches the escape template
            # pool instead of falling to the generic "advances to a
            # better position" pool.
            try:
                self.commentary.log_event(
                    action_type=ActionType.ESCAPE,
                    actor=defender.name,
                    target=attacker.name,
                    action="escape",
                    success=True,
                    damage=0.0,
                    exchange_num=exchange_num,
                )
            except Exception:
                pass

            self.fight_state.submission_active = False
            self.fight_state.submission_type = None
            self.fight_state.submission_attacker_id = None
            self.fight_state.submission_progress = 0.0
            self.fight_state.submission_escape_progress = 0.0

        return None
    
    def _log_finish(self, winner_id: str, method: str, exchange_num: int):
        """Log a fight finish with guaranteed dramatic buildup"""
        winner, _ = self._get_fighter_and_state(winner_id)
        loser, _ = self._get_opponent_and_state(winner_id)
        
        # === GUARANTEED FINISH BUILDUP ===
        # Generate dramatic buildup before the finish call
        # This ensures finishes never feel abrupt
        method_lower = method.lower()
        
        if "ko" in method_lower or "tko" in method_lower:
            # Full dramatic sequence for KO/TKO
            # Uses existing FINISH_SEQUENCE templates
            self.commentary.generate_full_finish_sequence(winner.name, loser.name)
        elif "submission" in method_lower:
            # Shorter buildup for submissions (they have their own drama)
            # Just add the "locked in tight" moment
            sub_buildup = [
                f"{winner.name} has it LOCKED IN! {loser.name} is in DEEP!",
                f"The submission is TIGHT! {loser.name} has nowhere to go!",
                f"{loser.name} is caught! This could be it!",
                f"{winner.name} cranks the hold! TAP OR SNAP!",
            ]
            self.commentary.commentary_log.append(self.commentary.rng.choice(sub_buildup))
        
        # Now log the actual finish event
        self.commentary.log_event(
            action_type=ActionType.FINISH,
            actor=winner.name,
            target=loser.name,
            action=method,
            success=True,
            exchange_num=exchange_num
        )
        
        self.finished = True
        self.finish_result = (winner_id, method)
        self.finish_round = self.current_round
        self.finish_exchange = exchange_num
    
    def _simulate_round(self) -> Optional[Tuple[str, str]]:
        """Simulate a complete round"""
        self.current_round += 1
        self._init_round()
        
        # Start round commentary
        self.commentary.start_round(self.current_round)
        
        # Simulate exchanges
        for exchange in range(1, self.config.exchanges_per_round + 1):
            result = self._simulate_exchange(exchange)
            
            if result:
                # IMPORTANT: Store round stats BEFORE returning on a finish
                # Otherwise stats will be 0 for fights that end mid-round
                self.all_round_stats.append({
                    self.fighter1.fighter_id: self.round_stats[self.fighter1.fighter_id],
                    self.fighter2.fighter_id: self.round_stats[self.fighter2.fighter_id]
                })
                self.finish_round = self.current_round
                self.finish_exchange = exchange
                return result
            
            # Stamina recovery
            self.fighter1_state.recover_stamina(0.5)
            self.fighter2_state.recover_stamina(0.5)
            
            # NOTE: Health regain happens per-ROUND in FighterState.new_round()
            # (fight_engine.py lines 520-523) - corner work, catching breath, etc.
            # Per-exchange regain was removed to fix double-healing bug.
            
            # === CONTROL TIME TRACKING (per exchange) ===
            # Ground control: top fighter accumulates control time
            if self.fight_state.is_ground and self.fight_state.top_fighter_id:
                self.round_stats[self.fight_state.top_fighter_id].ground_control_time += 1.0
                self.round_stats[self.fight_state.top_fighter_id].control_time += 1.0
            # Clinch control: cage controller accumulates control time
            elif self.fight_state.is_clinch:
                if self.fight_state.cage_controller_id:
                    self.round_stats[self.fight_state.cage_controller_id].clinch_control_time += 1.0
                    self.round_stats[self.fight_state.cage_controller_id].control_time += 1.0
            
            # Rock duration countdown
            # === CORNER BONUS: Composure help when rocked ===
            # Good corners help fighters recover from being hurt faster
            if self.fighter1_state.is_rocked:
                # Base countdown is 1, corner bonus adds chance for extra recovery
                recovery = 1
                if self.corner_bonus_f1 > 0 and random.random() < self.corner_bonus_f1:
                    recovery += 1  # Corner helps clear their head faster
                self.fighter1_state.rock_duration -= recovery
                if self.fighter1_state.rock_duration <= 0:
                    self.fighter1_state.is_rocked = False
                    # ── Survived the storm — adrenaline surge ──
                    # ~12% chance: fighter who survives being rocked
                    # gets a brief momentum burst. "Hurt and dangerous."
                    if random.random() < 0.12:
                        self.fighter1_state.momentum = min(
                            100, self.fighter1_state.momentum + 30)
                        self.fighter1_state._surge_exchanges = 3

            if self.fighter2_state.is_rocked:
                recovery = 1
                if self.corner_bonus_f2 > 0 and random.random() < self.corner_bonus_f2:
                    recovery += 1
                self.fighter2_state.rock_duration -= recovery
                if self.fighter2_state.rock_duration <= 0:
                    self.fighter2_state.is_rocked = False
                    if random.random() < 0.12:
                        self.fighter2_state.momentum = min(
                            100, self.fighter2_state.momentum + 30)
                        self.fighter2_state._surge_exchanges = 3
            
            # Referee standup check - only if on the ground
            if (self.fight_state.position not in STANDING_POSITIONS and
                self.fight_state.position not in CLINCH_POSITIONS):
                
                # Check if there was meaningful ground action this exchange
                # If yes, reset inactivity counter (active fighting)
                # If no, increment inactivity counter
                if getattr(self, '_ground_action_this_exchange', False):
                    # Active ground fighting - reset inactivity
                    self.fight_state.ground_inactivity = 0
                else:
                    # No meaningful action - increment inactivity.
                    # Bug V — dominant positions count as half-activity:
                    # holding back mount / mount / side control is real
                    # work even without a flashy transition this exchange.
                    # GROUND-TIME-L2-SHIP1: asymmetric ref stand-up.
                    # Dominant positions (legit top control — mount /
                    # back mount / side control) accrue inactivity
                    # slower so the referee doesn't stand up a legit
                    # grappler working position. Non-dominant ground
                    # (guard, inferior, scramble) accrues faster so a
                    # stalled scramble gets stood up. Bug V's activity-
                    # reset on any grappling attempt is untouched — this
                    # only affects the WEIGHT of an idle exchange, not
                    # whether an active exchange resets the counter.
                    # Partial mitigation of striker-mirror ground-time
                    # inflation (~35% → 32.5% per DIAG2 probe). The full
                    # fix is upstream at DIAG2-D (control-to-win
                    # conversion — wrestler dominates ground but loses
                    # the fight in wrestler-vs-striker).
                    if self.fight_state.position in DOMINANT_POSITIONS:
                        self.fight_state.ground_inactivity += 0.25
                    else:
                        self.fight_state.ground_inactivity += 2

                    if self.fight_state.ground_inactivity >= self.config.standup_threshold:
                        # Log the referee standup
                        self.commentary.log_event(
                            action_type=ActionType.STAND_UP,
                            actor="Referee",
                            target="",
                            action="ref_standup",
                            success=True,
                            damage=0.0,
                            exchange_num=exchange
                        )
                        self.fight_state.position = Position.STANDING_OPEN
                        self.fight_state.top_fighter_id = None
                        self.fight_state.ground_inactivity = 0
        
        # ── Between-round stoppages ──────────────────────
        # P5-A: Doctor + corner stoppages routed through the
        # central check_stoppage() call with is_between_round=True.
        # The cut carve-out (F11 per census) is preserved behind
        # FI_CUT_WRITER_ENABLED because it reads a separate
        # accumulator (damage.cuts) that the health line does not
        # consume — see census.md and P5-A spec §4 (carve-outs).
        # Only fires if another round remains.
        if self.current_round < self.config.scheduled_rounds:
            for _ftr, _ftr_state, _opp in [
                (self.fighter1, self.fighter1_state, self.fighter2),
                (self.fighter2, self.fighter2_state, self.fighter1),
            ]:
                _stop = None

                # ── Cut carve-out (F11) — private accumulator + threshold ──
                # P5-A CARVE-OUT: structural cuts read damage.cuts with
                # one plain threshold. Not routed through check_stoppage
                # because the health line doesn't consume cut damage.
                # Flag currently False on disk (C21 dark). P5-B flips.
                if _wreg.FI_CUT_WRITER_ENABLED:
                    _cut_thr = self.config.doctor_check_cut_threshold
                    if (_ftr_state.damage.cuts >= _cut_thr
                            and not _stop):
                        _cut_stop_chance = min(
                            _CUT_DOC_MAX,
                            (_ftr_state.damage.cuts - (_cut_thr - 1))
                            * _CUT_DOC_STEP)
                        _cut_stop_chance *= max(
                            _CUT_DOC_HEART_FLOOR,
                            1 - (getattr(_ftr, 'heart', 70)
                                 / _CUT_DOC_HEART_DIV))
                        if random.random() < _cut_stop_chance:
                            # DOC-STOP-OFF1 (Van 2026-12-21): gated; writer
                            # preserved. `_DOCTOR_STOPPAGES_ENABLED` was
                            # bound at this module's import time via a
                            # `from fight_engine import ...` at the top.
                            # Flip the attribute on `fight_engine` BEFORE
                            # fi is imported to switch the engine on.
                            # When off: the roll above is consumed exactly
                            # as today (byte-identity of ON preserved);
                            # _stop is NOT set and the window event is
                            # NOT emitted — the fight continues the round.
                            if _DOCTOR_STOPPAGES_ENABLED:
                                _stop = "TKO (Doctor Stoppage - Cuts)"
                                _win(self, "doctor_cut_stoppage", "fire",
                                     actor_name="Doctor",
                                     target_name=_ftr.name,
                                     exchange_num=None,
                                     extra={"cuts": _ftr_state.damage.cuts,
                                            "chance": _cut_stop_chance})

                # --- P5-A CENTRAL BETWEEN-ROUND CHECK ---------------
                # Health as stoppage pressure. Naming table picks
                # TKO (Doctor Stoppage) / TKO (Corner Stoppage) /
                # TKO (Doctor Stoppage - Cuts) based on circumstances
                # at fire time. Replaces the F12 + F13 rolls.
                if not _stop:
                    _ctx = {
                        'is_between_round': True,
                        'current_round': self.current_round,
                        'attacker_is_top': False,
                        'position': '',
                        'target_area': '',
                        'strike_value': '',
                        'rocked_unanswered': False,
                        'unanswered_streak': 0,
                        # P5-C GROUP A P4a — between-round: fighters
                        # return to corners; position doesn't apply,
                        # safe_in_guard stays False by construction.
                        'safe_in_guard': False,
                    }
                    _stop = check_stoppage(_ftr_state, _ftr, _ctx)

                if _stop:
                    self._log_finish(
                        _opp.fighter_id, _stop,
                        self.config.exchanges_per_round)
                    return (_opp.fighter_id, _stop)

        # Score the round — pass INFLICTED KD counts (score_round renamed
        # params post-#22 fix; fight_model_v1_0 §7). fighter_state.
        # knockdowns_this_round is KDs SUFFERED, so fighter2's suffered =
        # fighter1's inflicted.
        score1, score2 = score_round(
            self.round_stats[self.fighter1.fighter_id],
            self.round_stats[self.fighter2.fighter_id],
            self.fighter2_state.knockdowns_this_round,  # kd_inflicted_by_1
            self.fighter1_state.knockdowns_this_round   # kd_inflicted_by_2
        )
        
        self.round_scores.append((score1, score2))
        
        # Store round stats
        self.all_round_stats.append({
            self.fighter1.fighter_id: self.round_stats[self.fighter1.fighter_id],
            self.fighter2.fighter_id: self.round_stats[self.fighter2.fighter_id]
        })
        
        # End round commentary - pass control time data for accurate round description
        control_time_data = {
            self.fighter1.name: self.round_stats[self.fighter1.fighter_id].control_time,
            self.fighter2.name: self.round_stats[self.fighter2.fighter_id].control_time
        }
        self.commentary.end_round(score1, score2, control_time_data)
        
        return None
    
    def simulate(self) -> NarratedFightResult:
        """
        Simulate the complete fight with commentary.
        
        Returns a NarratedFightResult with full stats and narrative.
        """
        self._init_fight()
        
        # Simulate rounds
        for round_num in range(1, self.config.scheduled_rounds + 1):
            result = self._simulate_round()
            
            if result:
                winner_id, method, *_sub_extra = result
                _sub_type_str = _sub_extra[0] if _sub_extra else ""
                return self._build_finish_result(winner_id, method, _sub_type_str)
        
        # Decision
        return self._build_decision_result()
    
    def _build_finish_result(self, winner_id: str, method: str, sub_type: str = "") -> NarratedFightResult:
        """Build result for a finish"""
        winner, winner_state = self._get_fighter_and_state(winner_id)
        loser, loser_state = self._get_opponent_and_state(winner_id)
        
        time_str = self.commentary.get_time_str(
            self.finish_exchange, 
            self.config.exchanges_per_round
        )
        
        # Build stats
        f1_stats = []
        f2_stats = []
        for round_stats in self.all_round_stats:
            f1_stats.append(round_stats[self.fighter1.fighter_id].to_dict())
            f2_stats.append(round_stats[self.fighter2.fighter_id].to_dict())
        
        # Get commentary output
        fight_narrative = self.commentary.get_fight_narrative(
            winner=winner.name,
            method=method
        )
        
        # Determine bonuses
        performance_bonus = self.finish_round <= 2  # Early finish
        total_kd = sum(
            rs[winner_id].knockdowns 
            for rs in self.all_round_stats 
            if winner_id in rs
        )
        if total_kd >= 2:
            performance_bonus = True
        
        return NarratedFightResult(
            winner_id=winner_id,
            winner_name=winner.name,
            loser_id=loser.fighter_id,
            loser_name=loser.name,
            method=method,
            sub_type=sub_type,
            finish_round=self.finish_round,
            finish_time=time_str,
            total_rounds=self.current_round,
            fighter1_stats=f1_stats,
            fighter2_stats=f2_stats,
            fighter1_final_health=self.fighter1_state.health,
            fighter2_final_health=self.fighter2_state.health,
            round_summaries=[s.to_dict() if hasattr(s, 'to_dict') else {} 
                           for s in self.commentary.round_summaries],
            key_moments=[e.to_dict() for e in self.commentary.get_key_moments()],
            full_commentary=self.commentary.get_full_commentary(),
            fight_narrative=fight_narrative,
            performance_bonus=performance_bonus
        )
    
    def _build_decision_result(self) -> NarratedFightResult:
        """Build result for a decision"""
        # Tally scores
        total1 = sum(s[0] for s in self.round_scores)
        total2 = sum(s[1] for s in self.round_scores)
        
        # Simulate 3 judges with slight variance
        judge_scores = []
        judge_winners = []
        
        for _ in range(3):
            j1, j2 = total1, total2
            # Small variance per judge
            if random.random() < 0.1:
                variance = random.choice([-1, 1])
                if random.random() < 0.5:
                    j1 += variance
                else:
                    j2 += variance
            
            judge_scores.append((j1, j2))
            if j1 > j2:
                judge_winners.append(self.fighter1.fighter_id)
            elif j2 > j1:
                judge_winners.append(self.fighter2.fighter_id)
            else:
                judge_winners.append(None)
        
        # Determine winner
        f1_wins = judge_winners.count(self.fighter1.fighter_id)
        f2_wins = judge_winners.count(self.fighter2.fighter_id)
        
        if f1_wins >= 2:
            winner_id = self.fighter1.fighter_id
        elif f2_wins >= 2:
            winner_id = self.fighter2.fighter_id
        else:
            winner_id = None  # Draw
        
        # Decision type
        if winner_id:
            if f1_wins == 3 or f2_wins == 3:
                decision_type = "Unanimous"
            elif judge_winners.count(None) > 0:
                decision_type = "Majority"
            else:
                decision_type = "Split"
        else:
            decision_type = None
        
        # Build stats
        f1_stats = []
        f2_stats = []
        for round_stats in self.all_round_stats:
            f1_stats.append(round_stats[self.fighter1.fighter_id].to_dict())
            f2_stats.append(round_stats[self.fighter2.fighter_id].to_dict())
        
        # Get names
        if winner_id:
            winner, _ = self._get_fighter_and_state(winner_id)
            loser, _ = self._get_opponent_and_state(winner_id)
            winner_name = winner.name
            loser_id = loser.fighter_id
            loser_name = loser.name
            method = f"{decision_type} Decision"
        else:
            winner_name = self.fighter1.name
            loser_id = self.fighter2.fighter_id
            loser_name = self.fighter2.name
            method = "Draw"
        
        # Log decision
        self.commentary.log_event(
            action_type=ActionType.FINISH,
            actor=winner_name,
            target=loser_name,
            action=method,
            success=True,
            exchange_num=self.config.exchanges_per_round
        )
        
        fight_narrative = self.commentary.get_fight_narrative(
            winner=winner_name if winner_id else None,
            method=method
        )
        
        # Fight of the night check
        total_strikes = sum(
            rs[self.fighter1.fighter_id].significant_strikes_landed +
            rs[self.fighter2.fighter_id].significant_strikes_landed
            for rs in self.all_round_stats
        )
        total_damage = sum(
            rs[self.fighter1.fighter_id].damage_dealt +
            rs[self.fighter2.fighter_id].damage_dealt
            for rs in self.all_round_stats
        )
        fight_of_night = total_strikes > 50 and total_damage > 100
        
        return NarratedFightResult(
            winner_id=winner_id,
            winner_name=winner_name,
            loser_id=loser_id,
            loser_name=loser_name,
            method=method,
            finish_round=None,
            finish_time=None,
            total_rounds=self.config.scheduled_rounds,
            judge_scores=judge_scores,
            decision_type=decision_type,
            fighter1_stats=f1_stats,
            fighter2_stats=f2_stats,
            fighter1_final_health=self.fighter1_state.health,
            fighter2_final_health=self.fighter2_state.health,
            round_summaries=[s.to_dict() if hasattr(s, 'to_dict') else {}
                           for s in self.commentary.round_summaries],
            key_moments=[e.to_dict() for e in self.commentary.get_key_moments()],
            full_commentary=self.commentary.get_full_commentary(),
            fight_narrative=fight_narrative,
            fight_of_night=fight_of_night
        )


# ============================================================================
# CONVENIENCE FUNCTIONS
# ============================================================================

def simulate_narrated_fight(
    fighter1: FighterAttributes,
    fighter2: FighterAttributes,
    rounds: int = 3,
    is_title_fight: bool = False,
    is_main_event: bool = False,
    starting_stamina_f1: float = 100.0,
    starting_stamina_f2: float = 100.0,
    config: 'FightConfig' = None,
    gameplan_f1: Optional[Gameplan] = None,
    gameplan_f2: Optional[Gameplan] = None,
    card_slot: str = "prelim",
    intro_f1: Optional[dict] = None,
    intro_f2: Optional[dict] = None,
    heat_level: int = 0,
) -> NarratedFightResult:
    """
    Simulate a fight with full commentary.
    If config is provided, use it directly (preserves bridge
    per-fight tuning — damage_multiplier, thresholds, etc).
    Otherwise build config from fight type flags.

    GAMEPLAN-WIRE1: gameplan_f1 / gameplan_f2 are threaded to the
    simulator and on to select_action, but are not yet consumed
    (SHIP2 will activate the AGGRESSION dial). Defaults None → no-op.
    """
    # C46 SAVELOAD1 T5 fix (2026-09-06): these three fallbacks were pinned
    # to FI_FALLBACK (55, 0.48, 6) by `ba8cece` (2026-07-12 13:35:46
    # -0700). cc classification under Van's ruling: DRIFT of the pre-C45
    # default. Van ruled drop damage_multiplier; cc scope-addition also
    # drops standup_threshold=6 (see NarratedFightSimulator.__init__
    # rationale). Van approved 2026-09-06. Result: fallbacks inherit new
    # LIVE_PLAY (55, 0.24, 10). Production bridge always passes explicit
    # config; these fallbacks are reached only by direct
    # simulate_narrated_fight(config=None, ...) callers (statement from
    # code read, not measurement).
    if config is None:
        if is_title_fight:
            config = FightConfig(
                scheduled_rounds=5,
                is_title_fight=True,
                is_main_event=True,
            )
        elif is_main_event:
            config = FightConfig(
                scheduled_rounds=5,
                is_main_event=True,
            )
        else:
            config = FightConfig(
                scheduled_rounds=3,
            )

    if rounds == 5:
        config.scheduled_rounds = 5

    simulator = NarratedFightSimulator(
        fighter1, fighter2, config,
        starting_stamina_f1=starting_stamina_f1,
        starting_stamina_f2=starting_stamina_f2,
        gameplan_f1=gameplan_f1,
        gameplan_f2=gameplan_f2,
        card_slot=card_slot,
        is_main_event=is_main_event,
        intro_f1=intro_f1,
        intro_f2=intro_f2,
        heat_level=heat_level,
    )
    return simulator.simulate()


def quick_narrated_fight(
    f1_overall: int,
    f2_overall: int,
    f1_name: str = "Fighter One",
    f2_name: str = "Fighter Two",
    rounds: int = 3,
    f1_style: FightingStyle = FightingStyle.BALANCED,
    f2_style: FightingStyle = FightingStyle.BALANCED
) -> NarratedFightResult:
    """
    Quick fight simulation with generated fighters.
    
    Args:
        f1_overall: Fighter 1 overall rating (1-100)
        f2_overall: Fighter 2 overall rating (1-100)
        f1_name: Fighter 1 name
        f2_name: Fighter 2 name
        rounds: Number of rounds
        f1_style: Fighter 1 fighting style
        f2_style: Fighter 2 fighting style
        
    Returns:
        NarratedFightResult
    """
    fighter1 = FighterAttributes(
        fighter_id="fighter_1",
        name=f1_name,
        # Physical (6) — P3-4d added power
        strength=f1_overall, speed=f1_overall, cardio=f1_overall,
        chin=f1_overall, recovery=f1_overall, power=f1_overall,
        # Striking (4)
        boxing=f1_overall, kicks=f1_overall, clinch_striking=f1_overall,
        striking_defense=f1_overall,
        # Grappling (5)
        takedowns=f1_overall, takedown_defense=f1_overall,
        top_control=f1_overall, submissions=f1_overall, guard=f1_overall,
        # Clinch (1)
        clinch_control=f1_overall,
        # Mental (3)
        heart=f1_overall, fight_iq=f1_overall, composure=f1_overall,
        fighting_style=f1_style
    )
    
    fighter2 = FighterAttributes(
        fighter_id="fighter_2",
        name=f2_name,
        # Physical (6) — P3-4d added power
        strength=f2_overall, speed=f2_overall, cardio=f2_overall,
        chin=f2_overall, recovery=f2_overall, power=f2_overall,
        # Striking (4)
        boxing=f2_overall, kicks=f2_overall, clinch_striking=f2_overall,
        striking_defense=f2_overall,
        # Grappling (5)
        takedowns=f2_overall, takedown_defense=f2_overall,
        top_control=f2_overall, submissions=f2_overall, guard=f2_overall,
        # Clinch (1)
        clinch_control=f2_overall,
        # Mental (3)
        heart=f2_overall, fight_iq=f2_overall, composure=f2_overall,
        fighting_style=f2_style
    )
    
    return simulate_narrated_fight(fighter1, fighter2, rounds=rounds)


def get_fight_summary(result: NarratedFightResult) -> str:
    """Get a one-line fight summary"""
    return result.get_summary()


def print_fight_narrative(result: NarratedFightResult):
    """Print the full fight narrative"""
    print("=" * 60)
    print(result.get_summary())
    print("=" * 60)
    print()
    print(result.fight_narrative)
    print()
    if result.fight_of_night:
        print("ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â°ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¸ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚ÂÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â  FIGHT OF THE NIGHT CANDIDATE")
    if result.performance_bonus:
        print(f"ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â°ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¸ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚ÂÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â  PERFORMANCE OF THE NIGHT: {result.winner_name}")
