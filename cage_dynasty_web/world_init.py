# simulation/world_init.py
# World Initialization System
# Lines: ~1,800
#
# Generates the initial game world with:
# - AI camps at various tiers
# - Coaches for all camps (based on tier)
# - Fighters for all weight classes (~30 per division)
# - 2-3 years of simulated fight history with REAL EVENTS (Cage Dynasty 1, 2, etc.)
# - Established champions and rankings
# - Popularity system integrated from start

"""
Cage Dynasty - World Initialization

This module creates a living, breathing MMA world with history:
- Generates 20-30 AI training camps
- Creates ~270 fighters across all weight classes (~30 per division)
- Simulates 2-3 years of fight history as ACTUAL EVENTS (Cage Dynasty 1 through Cage Dynasty ~105)
- Establishes champions, rankings, and records
- Tracks popularity that carries into gameplay

Fighter count supports the cooldown system where 40-50% of
fighters are unavailable at any given time.

POPULARITY SYSTEM:
==================
Popularity (0-100) affects:
- Card positioning (star power)
- Sponsorship value
- Fight offers
- PPV/gate contribution

Popularity Sources:
- Skill tier at generation (elite starts higher)
- Wins: +2-3
- Finishes (KO/Sub): +5-7
- Title wins: +10-15
- Title defenses: +5-8
- Undefeated streak bonus
- Losses: -2-3
- Inactivity decay (after 6 months)

USAGE:
    from simulation.world_init import WorldInitializer
    
    initializer = WorldInitializer(game_state)
    initializer.initialize_world()
    
    # Get the starting event number for the player's game
    next_event_num = initializer.get_next_event_number()  # e.g., 106
"""

import math
import random
from typing import Dict, List, Optional, Tuple, Any, Set
from dataclasses import dataclass, field
from enum import Enum
import uuid

# Ship K4: canonical style generator (respects generation_weight + country bias)
try:
    from styles import generate_style_for_fighter
except ImportError:
    generate_style_for_fighter = None

# WORLDGEN-LADDER1: the pure OVR function from Stage A.
from ovr_pure import compute_ovr_from_stats

# C2a: every tunable band read from the creation-bands register.
import creation_bands as _cb

# WORLDGEN-LADDER1 F6: sport-wide generational draw — G ∈ {1..6} weights.
_WGL_G_WEIGHTS = _cb.GENERATIONAL_G_WEIGHTS
# WORLDGEN-LADDER1 F1: per-division K draw — K ∈ {1..5} weights.
_WGL_K_WEIGHTS = _cb.K_PER_DIVISION_WEIGHTS


def draw_k() -> int:
    """LADDER1b Stage A — per-division K draw. Weights kept at
    _WGL_K_WEIGHTS; one random.choices call per invocation."""
    return random.choices(list(_cb.K_PER_DIVISION_CHOICES), weights=list(_WGL_K_WEIGHTS), k=1)[0]


def draw_g() -> int:
    """LADDER1b Stage A — sport-wide generational G draw. Weights kept at
    _WGL_G_WEIGHTS; one random.choices call per invocation."""
    return random.choices(list(_cb.GENERATIONAL_G_CHOICES), weights=list(_WGL_G_WEIGHTS), k=1)[0]


# STAT-CURVE1 world-only soft knee. Applied EXACTLY ONCE per stat at the
# end of creation, on the full pre-limit value (post-template). Draws
# nothing from the random stream. The low/high limits default to the
# register's stat limits; pass (POWER_CLAMP_LO, POWER_CLAMP_HI) for power.
def _apply_world_curve(raw, lo=None, hi=None):
    knee = _cb.WORLD_CURVE_KNEE
    rate = _cb.WORLD_CURVE_RATE
    if raw <= knee:
        v = raw
    else:
        v = knee + (raw - knee) * rate
    v = int(round(v))
    _lo = _cb.STAT_CLAMP_LO if lo is None else lo
    _hi = _cb.WORLD_STAT_CLAMP_HI if hi is None else hi
    return max(_lo, min(_hi, v))


def _canonical_stat_defaults(attrs, skill_rating):
    """18-of-19 TRAINABLE stats keyed by engine names, with the same
    defaults _fighter_to_attributes applies when a key is missing.

    Power is caller-owned: _fighter_to_attributes carries the pre-gen
    power value; the target-rating gate seeds power = strength +
    POWER_STYLE_OFFSET[style] (deterministic part of the D18 model).
    """
    return dict(
        strength=attrs.get("strength", 65),
        speed=attrs.get("speed", 65),
        cardio=attrs.get("cardio", 70),
        chin=attrs.get("chin", 70),
        recovery=attrs.get("recovery", 65),
        boxing=attrs.get("boxing", skill_rating),
        kicks=attrs.get("kicks", skill_rating - 5),
        clinch_striking=attrs.get("clinch", skill_rating - 5),
        # Striking defence: the generator stores this roll as "accuracy"; fighters built with the newer stat names store it as "striking_defense". Read whichever is present so the rolled value is used, not the default.
        striking_defense=attrs.get("accuracy", attrs.get("striking_defense", skill_rating - 5)),
        takedowns=attrs.get("wrestling", skill_rating),
        takedown_defense=attrs.get("takedown_defense", skill_rating - 5),
        top_control=attrs.get("top_control", skill_rating - 5),
        submissions=attrs.get("submissions", skill_rating - 5),
        guard=attrs.get("bjj", skill_rating - 5),
        clinch_control=attrs.get("clinch_control", skill_rating - 5),
        heart=attrs.get("heart", 60),
        fight_iq=attrs.get("iq", 60),
        composure=attrs.get("composure", 60),
    )


def _target_ovr_for(attrs, style, skill_rating):
    """OVR the world will carry for this fighter once world-init
    finishes. Uses _canonical_stat_defaults for 18 stats and seeds
    power = clamp(strength + PSO[style]) — the deterministic part of
    _add_fighter_to_state's D18 model. The ±8 noise applied at
    persistence contributes up to ~0.5 OVR for most styles; the
    within-1 iteration budget absorbs it.
    """
    stats = _canonical_stat_defaults(attrs, skill_rating)
    try:
        from core.types import POWER_STYLE_OFFSET as _PSO
        _pso = _PSO.get(style, 0)
    except ImportError:
        _pso = 0
    stats["power"] = max(20, min(95, stats["strength"] + _pso))
    return compute_ovr_from_stats(stats, style)


# ============================================================================
# FULL FIGHT ENGINE SUPPORT (Optional - for realistic history)
# ============================================================================

FULL_ENGINE_AVAILABLE = False
try:
    from simulation.fight_engine import (
        simulate_fight as engine_simulate_fight,
        FighterAttributes,
        FightConfig,
    )
    # P3-2 CONSOLIDATION: pre-gen now routes through fi (the surviving
    # chassis per fight_model_v1_0 §1) via the same simulation-shim
    # discipline. fe.simulate_fight retained above so a fi import
    # failure can fall back to fe (bridge state under S4a).
    from simulation.fight_integration import (
        simulate_narrated_fight as engine_simulate_narrated_fight,
    )
    FULL_ENGINE_AVAILABLE = True
    print("✅ world_init: FULL fight engine loaded — pre-gen will use "
          "simulation.fight_integration (shimmed to web fight_integration; "
          "fe retained as fallback)")
except Exception as _fe_e:
    # PREGEN-FULL-ENGINE-FIX1: was silent (`except ImportError: pass`).
    # That silence hid the fact that pre-gen has been running the crude
    # simulate_fight_simple fallback since project launch — see fingerprint
    # analysis in the ship notes (74.9% at 21+ OVR gap = simple-engine
    # saturation math). Widened to Exception so syntax errors or module-
    # level raises also surface. Any hit here means every fresh save's
    # champion timeline is decided by coin flip, not ability.
    import sys as _sys
    print(f"🚨 world_init: FULL_ENGINE_AVAILABLE=False — "
          f"{type(_fe_e).__name__}: {_fe_e}", file=_sys.stderr)
    print("🚨 world_init: Pre-gen history sim will fall back to "
          "simulate_fight_simple (clamps favorite win rate at 74% "
          "regardless of OVR gap). Every fresh save's champions and belt "
          "lineages will be near-random. Check the SIMULATION-SHIM at "
          "cage_dynasty_web/simulation/__init__.py.", file=_sys.stderr)

# Popularity System (shared module)
POPULARITY_MODULE_AVAILABLE = False
try:
    from popularity import (
        calculate_popularity_change as shared_calculate_popularity_change,
        calculate_star_power as shared_calculate_star_power,
        is_main_event_worthy as shared_is_main_event_worthy,
    )
    POPULARITY_MODULE_AVAILABLE = True
except ImportError:
    pass

# Coach System (v2 - skill-based)
COACHES_AVAILABLE = False
CoachSystem = None
generate_coach = None
try:
    from systems.coaches import (
        CoachSystem,
        Coach,
        generate_coach,
        generate_starting_coach_options,
    )
    COACHES_AVAILABLE = True
except ImportError:
    pass

# Amateur System
AMATEUR_AVAILABLE = False
AmateurSystem = None
try:
    from systems.amateur import (
        AmateurSystem,
        create_amateur_system,
    )
    AMATEUR_AVAILABLE = True
except ImportError:
    pass

# Aging System (for during-sim aging, decline, retirement)
AGING_AVAILABLE = False
try:
    from aging import AgingSystem, calculate_retirement_probability
    AGING_AVAILABLE = True
except ImportError:
    pass

# Rivalry System (for during-sim rivalry seeding from repeat matchups)
RIVALRY_AVAILABLE = False
try:
    from rivalry import get_rivalry_system, FightContext
    RIVALRY_AVAILABLE = True
except ImportError:
    try:
        from narrative.rivalry import get_rivalry_system, FightContext
        RIVALRY_AVAILABLE = True
    except ImportError:
        pass

# SIMYEAR-DRAW1 — default ON in production. The module constant can be
# flipped OFF (e.g. in a probe) by setting
# `world_init.SIMYEAR_DRAW_RECORD_ON = False` before new_game.
SIMYEAR_DRAW_RECORD_ON: bool = True
# Runtime counter — incremented on each draw the branch handles.
SIMYEAR_DRAW_RECORD_COUNTER = 0

# Traits System (for AI fighter trait assignment at world gen)
TRAITS_AVAILABLE = False
try:
    from systems.traits import assign_traits as _assign_traits
    TRAITS_AVAILABLE = True
except ImportError:
    try:
        from traits import assign_traits as _assign_traits
        TRAITS_AVAILABLE = True
    except ImportError:
        pass


# ============================================================================
# NAME DATABASE (Comprehensive)
# ============================================================================

# Name generation — single source of truth
# Imported from name_database.py (28 countries, large pools)
try:
    from name_database import COUNTRY_NAMES, generate_unique_name as _gen_unique
except ImportError:
    # Fallback minimal pool if name_database not found
    COUNTRY_NAMES = {"United States": {"first": ["James","John","Michael","David","Chris","Ryan","Daniel","Marcus","Kevin","Brandon"], "last": ["Smith","Johnson","Williams","Brown","Jones","Garcia","Miller","Davis","Rodriguez","Martinez"]}}
    def _gen_unique(country, used): return 'Fighter ' + str(len(used)+1)

# Camp name components
CAMP_PREFIXES = [
    "Iron", "Steel", "Dragon", "Tiger", "Lion", "Wolf", "Apex", "Elite", "Prime", "Alpha",
    "Thunder", "Lightning", "Storm", "Phoenix", "Warrior", "Champion", "Victory", "Power", "Force", "Strike",
    "Combat", "Battle", "Fight", "War", "Gladiator", "Spartan", "Viking", "Samurai", "Ronin", "Shogun",
    "Cobra", "Viper", "Hawk", "Eagle", "Raven", "Bear", "Bull", "Ram", "Jaguar", "Panther",
    "Black", "Red", "Gold", "Silver", "Platinum", "Diamond", "Royal", "Imperial", "Supreme", "Ultimate",
    # Expansion — danger / scale / atmosphere / minerals / geography / temperament
    "Fury", "Savage", "Titan", "Colossus", "Golem",
    "Shadow", "Ghost", "Phantom", "Spectre", "Nomad",
    "Lone", "Wild", "Feral", "Primal", "Raw",
    "Stone", "Granite", "Bronze", "Obsidian",
    "Crimson", "Midnight", "Onyx", "Azure", "Scarlet",
    "Northern", "Southern", "Eastern", "Western", "Pacific",
    "Atlantic", "Arctic", "Desert", "Mountain", "Summit",
    "Peak", "Ridge", "Canyon", "Deadlock", "Hardline",
    "Relentless", "Ruthless", "Merciless", "Unstoppable",
]

CAMP_SUFFIXES = [
    "MMA", "Fight Team", "Combat", "Athletics", "Academy", "Gym", "Training Center", "Martial Arts",
    "Fighting", "Kombat", "Warriors", "Fighters", "Champions", "Elite", "Pro", "Sports",
    "Alliance", "Coalition", "Brotherhood", "Legion", "Squad", "Crew", "Unit", "Force",
    "Foundation", "Institute", "Performance", "Conditioning", "Systems", "Methods",
    # Expansion — facility types / collectives / power structures
    "Pit", "Den", "Lair", "Compound", "Bunker",
    "Barracks", "Outpost", "Base", "Fortress", "Stronghold",
    "Underground", "Project", "Initiative", "Collective",
    "Network", "Association", "Club", "Society", "Order",
    "Dynasty", "Empire", "Kingdom", "Regime", "Republic",
    "Syndicate", "Cartel", "Faction", "Division", "Corps",
]

# Weight class definitions
WEIGHT_CLASSES = [
    "Strawweight", "Flyweight", "Bantamweight", "Featherweight", "Lightweight",
    "Welterweight", "Middleweight", "Light Heavyweight", "Heavyweight"
]

WEIGHT_CLASS_RANGES = _cb.WEIGHT_CLASS_RANGES

# Fighters per division (min, max) — sourced from creation_bands register.
FIGHTERS_PER_DIVISION = _cb.FIGHTERS_PER_DIVISION


# ============================================================================
# POPULARITY CONSTANTS
# ============================================================================

# Starting popularity by skill tier — sourced from creation_bands register.
TIER_STARTING_POPULARITY = _cb.TIER_STARTING_POPULARITY

# Ordinary (NON_K) age at world creation. One normal draw per fighter
# with rejection outside [NON_K_AGE_MIN, NON_K_AGE_MAX]. NON_K_AGE_MEAN
# plus NON_K_AGE_DIV_SHIFT[weight_class] gives the per-division centre.
# Sourced from creation_bands register.
NON_K_AGE_MEAN = _cb.NON_K_AGE_MEAN
NON_K_AGE_STDEV = _cb.NON_K_AGE_STDEV
NON_K_AGE_MIN = _cb.NON_K_AGE_MIN
NON_K_AGE_MAX = _cb.NON_K_AGE_MAX
NON_K_AGE_DIV_SHIFT = _cb.NON_K_AGE_DIV_SHIFT

def _draw_non_k_age_normal(weight_class: str) -> int:
    """One normal draw for an ordinary fighter's age at world creation.
    Mean = NON_K_AGE_MEAN + div shift; stdev = NON_K_AGE_STDEV; integer;
    rejected and redrawn if outside [NON_K_AGE_MIN, NON_K_AGE_MAX]."""
    mu = NON_K_AGE_MEAN + NON_K_AGE_DIV_SHIFT.get(
        weight_class, _cb.NON_K_AGE_DIV_SHIFT_DEFAULT)
    while True:
        a = int(round(random.gauss(mu, NON_K_AGE_STDEV)))
        if NON_K_AGE_MIN <= a <= NON_K_AGE_MAX:
            return a


# Popularity changes from fight results
POPULARITY_WIN = (2, 4)              # Base win
POPULARITY_FINISH_BONUS = (3, 5)     # KO/TKO/SUB bonus (added to win)
POPULARITY_TITLE_WIN = (10, 15)      # Winning a title
POPULARITY_TITLE_DEFENSE = (5, 8)    # Defending title
POPULARITY_LOSS = (-3, -1)           # Base loss
POPULARITY_LOSS_STREAK_PENALTY = -2  # Per loss in streak (after 2)
POPULARITY_UNDEFEATED_BONUS = 2      # Per win while undefeated (after 3 wins)

# Popularity decay
POPULARITY_DECAY_THRESHOLD_WEEKS = 26  # 6 months
POPULARITY_DECAY_RATE = 2              # Per month inactive after threshold


# ============================================================================
# CARD BUILDING CONSTANTS
# ============================================================================

# Card slot scoring - blend of rank and popularity
RANK_WEIGHT = 0.7       # 70% rank importance
POPULARITY_WEIGHT = 0.3  # 30% popularity importance

# Main event requirements (must meet at least one)
MAIN_EVENT_REQUIREMENTS = {
    "title_fight": True,                    # Any title fight
    "combined_popularity": 120,             # Both fighters combined
    "top_3_clash": True,                    # Both fighters top 3 ranked
    "champion_involved": True,              # Either fighter is/was champion
}

# Minimum requirements for main event (non-title)
MAIN_EVENT_MIN_RANK = 5  # At least one fighter must be top 5


# ============================================================================
# FOUNDING-ROW PREDICATE (FOUNDING-ROW2, 2026-09-15)
# ============================================================================
# The founding row is the synthetic fight_history entry appended at
# crown_initial_champions (this module, :1984-1995) — the "tombstone"
# marking the inaugural crowning. It carries method="Inaugural Crown"
# and event_name starting with "Cage Dynasty Founding — {WC}
# Championship". By ruling 3, it must not count in streak or record.
#
# CONVENTION: detect on the "Inaugural"/"Founding" string in method or
# event_name; event_number in (None, 0) is a prefilter, not the key.
# Ruling 1 forbids won_week == 0 as the detector (the season-opener
# stub also writes week 0 — same two-clocks collision as REMATCH-
# COOLDOWN1's pre-gen/live axis split).
#
# Single source of truth for the whole repo. save_invariants imports
# this; the bridge streak/record readers will filter through it in the
# FOUNDING-ROW2 fix commit.
def is_founding_row(h: Dict[str, Any]) -> bool:
    """T-2 detector: True iff this fight_history row is a founding-
    champion tombstone. Keys on method/event_name string; event_number
    in (None, 0) is a prefilter, not the detector. Ruling 1 forbids
    detecting on won_week == 0.
    """
    en = h.get("event_number")
    if en not in (None, 0):
        return False
    m = str(h.get("method", "") or "")
    ev = str(h.get("event_name", "") or "")
    return ("Inaugural" in m or "Founding" in m
            or "Founding" in ev or "Inaugural" in ev)


# ============================================================================
# DATA STRUCTURES
# ============================================================================

@dataclass
class GeneratedFighter:
    """Represents a generated fighter before adding to game state"""
    fighter_id: str
    name: str
    country: str
    weight_class: str
    age: int
    
    # Physical attributes
    height: int  # cm
    reach: int   # cm
    weight: float  # lbs
    
    # Core stats (1-100)
    attributes: Dict[str, int] = field(default_factory=dict)
    
    # Fighting style
    style: str = "Balanced"
    stance: str = "Orthodox"
    
    # Record (built during history simulation)
    wins: int = 0
    losses: int = 0
    draws: int = 0
    ko_wins: int = 0       # Track finish types for excitement factor
    sub_wins: int = 0
    
    # Career info
    camp_id: Optional[str] = None
    ranking: Optional[int] = None
    is_champion: bool = False
    
    # Skill tier for simulation
    skill_rating: int = 50  # Overall rating for matchmaking
    skill_tier: str = "average"  # Track original tier

    # Potential ceiling — bounds how high attributes can grow over career.
    # Bridge reads this into _fighter_data["potential"] and the training
    # loop consults it in _diminishing_gain. Default 75 = Average grade
    # mid-band; overwritten by generate_fighter with grade-band logic.
    potential_ceiling: int = 75

    # POPULARITY SYSTEM
    popularity: int = 10  # 0-100, affects card position, sponsorships, etc.
    
    # Fight history - list of fight records with event names
    fight_history: List[Dict[str, Any]] = field(default_factory=list)
    
    # Streak tracking
    current_win_streak: int = 0
    current_loss_streak: int = 0

    # Activity tracking (for decay)
    last_fight_week: int = 0

    # Lifecycle (aging-during-sim)
    is_active: bool = True
    retirement_age: Optional[int] = None
    retirement_week: Optional[int] = None

    # Body frame relative to weight class. Drives cut severity and
    # division-move alerts. Assigned in generate_fighters() after construction.
    body_frame: int = 5
    natural_weight_class: str = ""

    # Personality — drives challenge acceptance and offer frequency.
    # Assigned in generate_fighters() after construction.
    personality: str = ""

    # GENERATOR1 Phase B — specialist template name (identity trait).
    # None for non-template fighters (88% of pool). Set at
    # generate_fighter time when the 12% template roll fires.
    # Stored so _persist_fighter_to_gs can prepend it as the first
    # trait in _fdata['traits'].
    template_name: Optional[str] = None

    # WORLDGEN-LADDER1 provenance. role ∈ {None,"K_EST","K_RIS","NON_K"};
    # generational = True when picked by F6; target_rating is the OVR
    # target the iterative shift aimed at; creating_path is
    # "world_init" (main loop) or "replacement_prospect" (post-retire
    # spawn). Lives on the in-memory GeneratedFighter only — shipped
    # code does not persist test bookkeeping into _fighter_data.
    role: Optional[str] = None
    generational: bool = False
    target_rating: Optional[int] = None
    creating_path: str = "world_init"


@dataclass
class GeneratedCamp:
    """Represents a generated AI camp"""
    camp_id: str
    name: str
    location: str
    tier: str  # GARAGE, LOCAL, REGIONAL, NATIONAL, ELITE
    reputation: int
    balance: int
    fighter_ids: List[str] = field(default_factory=list)
    coach_ids: List[str] = field(default_factory=list)
    # Ship Coach-3: dominant coach_type derived from camp's fighter
    # styles. Empty until generate_coaches() runs. Read by future
    # AI training paths; pure data field today.
    dominant_coach_type: str = ""


@dataclass
class SimulatedFight:
    """Record of a simulated historical fight"""
    winner_id: str
    loser_id: str
    method: str  # KO, TKO, SUB, DEC — collapsed for existing consumers
    round_ended: int
    was_title_fight: bool = False
    event_name: str = ""           # e.g., "Cage Dynasty 47"
    event_number: int = 0          # e.g., 47
    card_slot: str = "prelim"      # main_event, co_main, main_card, prelim, early_prelim
    weight_class: str = ""
    winner_name: str = ""
    loser_name: str = ""
    # FINISH-DETAIL-PERSIST: engine already names finishes ("KO (Head Kick)",
    # "SUB (armbar)"). Preserve here so consumers (KOTY/SOTY, profile, future
    # signature detector) don't need to re-derive. Canonical form via
    # awards.canonical_specialty_method(); see docstring there.
    specialty_method: str = ""
    # Loser's rank at fight time (0 = champion, 1-15 = ranked, None = unranked).
    # Bundled here per Van's ship spec — same write path as specialty_method.
    opponent_rank_at_fight: Optional[int] = None


@dataclass
class SimulatedEvent:
    """
    Represents a complete fight card event.
    
    UFC-style structure:
    - Main Event (1): Title fight or star power match
    - Co-Main (1): High-profile bout
    - Main Card (3): Ranked fights
    - Prelims (4): Lower ranked
    - Early Prelims (3): Unranked prospects
    """
    event_number: int              # Cage Dynasty event number (1, 2, 3, ...)
    event_name: str                # "Cage Dynasty 1", "Cage Dynasty 2", etc.
    week_number: int               # Week in simulation when this occurred
    
    # Fights organized by card position
    main_event: Optional[SimulatedFight] = None
    co_main: Optional[SimulatedFight] = None
    main_card: List[SimulatedFight] = field(default_factory=list)
    prelims: List[SimulatedFight] = field(default_factory=list)
    early_prelims: List[SimulatedFight] = field(default_factory=list)
    
    @property
    def all_fights(self) -> List[SimulatedFight]:
        """Get all fights in card order"""
        fights = []
        if self.main_event:
            fights.append(self.main_event)
        if self.co_main:
            fights.append(self.co_main)
        fights.extend(self.main_card)
        fights.extend(self.prelims)
        fights.extend(self.early_prelims)
        return fights
    
    @property
    def total_fights(self) -> int:
        count = 0
        if self.main_event:
            count += 1
        if self.co_main:
            count += 1
        count += len(self.main_card)
        count += len(self.prelims)
        count += len(self.early_prelims)
        return count
    
    def to_dict(self) -> Dict[str, Any]:
        """Serialize event for saving"""
        return {
            "event_number": self.event_number,
            "event_name": self.event_name,
            "week_number": self.week_number,
            "main_event": self._fight_to_dict(self.main_event),
            "co_main": self._fight_to_dict(self.co_main),
            "main_card": [self._fight_to_dict(f) for f in self.main_card],
            "prelims": [self._fight_to_dict(f) for f in self.prelims],
            "early_prelims": [self._fight_to_dict(f) for f in self.early_prelims],
        }
    
    def _fight_to_dict(self, fight: Optional[SimulatedFight]) -> Optional[Dict]:
        if not fight:
            return None
        return {
            "winner_id": fight.winner_id,
            "loser_id": fight.loser_id,
            "winner_name": fight.winner_name,
            "loser_name": fight.loser_name,
            "method": fight.method,
            "round_ended": fight.round_ended,
            "was_title_fight": fight.was_title_fight,
            "card_slot": fight.card_slot,
            "weight_class": fight.weight_class,
            # FINISH-DETAIL-PERSIST
            "specialty_method": fight.specialty_method,
            "opponent_rank_at_fight": fight.opponent_rank_at_fight,
        }


@dataclass
class BeltReign:
    """Record of a single championship reign"""
    champion_id: str
    champion_name: str
    weight_class: str
    
    # Reign timeline
    won_week: int                    # Week number belt was won
    won_event: str                   # Event name (e.g., "Cage Dynasty 15")
    won_from: Optional[str] = None   # Fighter ID of previous champion (None = inaugural)
    won_from_name: Optional[str] = None
    won_method: str = ""             # How they won the belt
    
    # Reign stats
    successful_defenses: int = 0
    
    # Reign end (filled when they lose)
    lost_week: Optional[int] = None
    lost_event: Optional[str] = None
    lost_to: Optional[str] = None
    lost_to_name: Optional[str] = None
    lost_method: Optional[str] = None
    
    @property
    def is_active(self) -> bool:
        """True if this reign is still active"""
        return self.lost_week is None
    
    @property
    def reign_length_weeks(self) -> int:
        """Length of reign in weeks (ongoing or completed)"""
        if self.lost_week:
            return self.lost_week - self.won_week
        return 0  # Will be calculated live during game
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "champion_id": self.champion_id,
            "champion_name": self.champion_name,
            "weight_class": self.weight_class,
            "won_week": self.won_week,
            "won_event": self.won_event,
            "won_from": self.won_from,
            "won_from_name": self.won_from_name,
            "won_method": self.won_method,
            "successful_defenses": self.successful_defenses,
            "lost_week": self.lost_week,
            "lost_event": self.lost_event,
            "lost_to": self.lost_to,
            "lost_to_name": self.lost_to_name,
            "lost_method": self.lost_method,
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "BeltReign":
        return cls(**data)


class BeltHistory:
    """
    Tracks the complete history of a championship belt.
    
    For each weight class, maintains:
    - List of all reigns in chronological order
    - Current champion reference
    - Stats like longest reign, most defenses, etc.
    """
    
    def __init__(self):
        # All reigns by weight class (chronological order)
        self.reigns: Dict[str, List[BeltReign]] = {wc: [] for wc in WEIGHT_CLASSES}
        
        # Current champions (quick reference)
        self.current_champions: Dict[str, str] = {}  # weight_class -> fighter_id
    
    def crown_initial_champion(
        self,
        fighter_id: str,
        fighter_name: str,
        weight_class: str,
        week: int,
        event_name: str,
        won_method: str = "Inaugural Champion",
    ) -> BeltReign:
        """Crown the inaugural champion of a division (or a vacant-title winner via won_method override)"""
        reign = BeltReign(
            champion_id=fighter_id,
            champion_name=fighter_name,
            weight_class=weight_class,
            won_week=week,
            won_event=event_name,
            won_from=None,  # Inaugural / vacated belt — no predecessor
            won_from_name=None,
            won_method=won_method,
        )
        self.reigns[weight_class].append(reign)
        self.current_champions[weight_class] = fighter_id
        return reign
    
    def title_changes_hands(
        self,
        new_champion_id: str,
        new_champion_name: str,
        old_champion_id: str,
        old_champion_name: str,
        weight_class: str,
        week: int,
        event_name: str,
        method: str,
    ) -> BeltReign:
        """Record a title change"""
        # End the previous reign
        if self.reigns[weight_class]:
            old_reign = self.reigns[weight_class][-1]
            if old_reign.is_active:
                old_reign.lost_week = week
                old_reign.lost_event = event_name
                old_reign.lost_to = new_champion_id
                old_reign.lost_to_name = new_champion_name
                old_reign.lost_method = method
        
        # Start new reign
        reign = BeltReign(
            champion_id=new_champion_id,
            champion_name=new_champion_name,
            weight_class=weight_class,
            won_week=week,
            won_event=event_name,
            won_from=old_champion_id,
            won_from_name=old_champion_name,
            won_method=method,
        )
        self.reigns[weight_class].append(reign)
        self.current_champions[weight_class] = new_champion_id
        return reign
    
    def record_title_defense(self, weight_class: str) -> None:
        """Record a successful title defense"""
        if self.reigns[weight_class]:
            current_reign = self.reigns[weight_class][-1]
            if current_reign.is_active:
                current_reign.successful_defenses += 1

    def vacate_belt(self, weight_class: str, week: int, event_name: str, reason: str = "Retired") -> None:
        """End the current reign without crowning a new champion. Belt sits vacant until next title fight."""
        if self.reigns[weight_class]:
            current_reign = self.reigns[weight_class][-1]
            if current_reign.is_active:
                current_reign.lost_week = week
                current_reign.lost_event = event_name
                current_reign.lost_to = None
                current_reign.lost_to_name = None
                current_reign.lost_method = reason
        self.current_champions.pop(weight_class, None)
    
    def get_current_champion(self, weight_class: str) -> Optional[str]:
        """Get current champion ID for a weight class"""
        return self.current_champions.get(weight_class)
    
    def get_current_reign(self, weight_class: str) -> Optional[BeltReign]:
        """Get current reign for a weight class"""
        if self.reigns[weight_class]:
            reign = self.reigns[weight_class][-1]
            if reign.is_active:
                return reign
        return None
    
    def get_all_reigns(self, weight_class: str) -> List[BeltReign]:
        """Get all reigns for a weight class"""
        return self.reigns[weight_class]
    
    def get_fighter_reigns(self, fighter_id: str) -> List[BeltReign]:
        """Get all reigns by a specific fighter across all divisions"""
        reigns = []
        for wc_reigns in self.reigns.values():
            for reign in wc_reigns:
                if reign.champion_id == fighter_id:
                    reigns.append(reign)
        return reigns
    
    def get_longest_reign(self, weight_class: str) -> Optional[BeltReign]:
        """Get the longest reign in a division"""
        completed = [r for r in self.reigns[weight_class] if not r.is_active]
        if not completed:
            return None
        return max(completed, key=lambda r: r.reign_length_weeks)
    
    def get_most_defenses(self, weight_class: str) -> Optional[BeltReign]:
        """Get the reign with most defenses in a division"""
        if not self.reigns[weight_class]:
            return None
        return max(self.reigns[weight_class], key=lambda r: r.successful_defenses)
    
    def to_dict(self) -> Dict[str, Any]:
        """Serialize belt history for saving"""
        return {
            "reigns": {
                wc: [reign.to_dict() for reign in reigns]
                for wc, reigns in self.reigns.items()
            },
            "current_champions": self.current_champions.copy(),
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "BeltHistory":
        """Deserialize from save data"""
        history = cls()
        for wc, reign_dicts in data.get("reigns", {}).items():
            if wc in history.reigns:
                history.reigns[wc] = [BeltReign.from_dict(r) for r in reign_dicts]
        history.current_champions = data.get("current_champions", {}).copy()
        return history


# ============================================================================
# POPULARITY HELPER FUNCTIONS
# ============================================================================

def calculate_starting_popularity(skill_tier: str, amateur_bonus: int = 0) -> int:
    """
    Calculate starting popularity based on skill tier and amateur success.
    
    Args:
        skill_tier: Fighter's skill tier (elite, top, good, average, developing, novice)
        amateur_bonus: Bonus from amateur career (tournament wins, etc.)
        
    Returns:
        Starting popularity (0-100)
    """
    pop_range = TIER_STARTING_POPULARITY.get(skill_tier, _cb.TIER_POP_DEFAULT_BAND)
    base_pop = random.randint(pop_range[0], pop_range[1])
    
    # Add amateur bonus (capped)
    total = base_pop + min(amateur_bonus, _cb.AMATEUR_BONUS_CAP)
    
    return max(_cb.POPULARITY_CLAMP_LO, min(_cb.POPULARITY_CLAMP_HI, total))


def calculate_popularity_change(
    won: bool,
    method: str,
    was_title_fight: bool,
    was_title_defense: bool,
    win_streak: int,
    loss_streak: int,
    current_popularity: int,
) -> int:
    """
    Calculate popularity change from a fight result.
    Uses shared popularity module when available, otherwise local calculation.
    """
    # Use shared module if available
    if POPULARITY_MODULE_AVAILABLE:
        return shared_calculate_popularity_change(
            won=won,
            method=method,
            was_title_fight=was_title_fight,
            was_title_defense=was_title_defense,
            win_streak=win_streak,
            loss_streak=loss_streak,
            current_popularity=current_popularity,
        )
    
    # Fallback: local calculation
    change = 0
    
    if won:
        # Base win bonus
        change += random.randint(*POPULARITY_WIN)
        
        # Finish bonus
        if method in ("KO", "TKO", "SUB"):
            change += random.randint(*POPULARITY_FINISH_BONUS)
        
        # Title bonuses
        if was_title_fight:
            if was_title_defense:
                change += random.randint(*POPULARITY_TITLE_DEFENSE)
            else:
                change += random.randint(*POPULARITY_TITLE_WIN)
        
        # Undefeated bonus (after 3 wins)
        if win_streak > 3 and loss_streak == 0:
            change += POPULARITY_UNDEFEATED_BONUS
    else:
        # Base loss penalty
        change += random.randint(*POPULARITY_LOSS)
        
        # Additional penalty for losing streak
        if loss_streak > 2:
            change += POPULARITY_LOSS_STREAK_PENALTY * (loss_streak - 2)
    
    # Apply diminishing returns at high popularity
    if current_popularity > 80 and change > 0:
        change = change // 2
    
    return change


def calculate_star_power(
    fighter1_rank: Optional[int],
    fighter2_rank: Optional[int],
    fighter1_popularity: int,
    fighter2_popularity: int,
    is_title_fight: bool,
) -> float:
    """
    Calculate combined star power for card positioning.
    
    Higher star power = higher card position.
    
    Args:
        fighter1_rank: Rank of fighter 1 (None = unranked, 0 = champion)
        fighter2_rank: Rank of fighter 2
        fighter1_popularity: Popularity of fighter 1
        fighter2_popularity: Popularity of fighter 2
        is_title_fight: Whether this is a title fight
        
    Returns:
        Star power score (0-200+)
    """
    # Title fights always get priority
    if is_title_fight:
        return 300  # Guaranteed main event consideration
    
    # Calculate rank score (lower rank = higher score)
    def rank_to_score(rank: Optional[int]) -> float:
        if rank is None or rank < 0:
            return 5  # Unranked
        if rank == 0:
            return 100  # Champion
        if rank <= 3:
            return 80 - (rank * 5)  # Top 3: 75, 70, 65
        if rank <= 5:
            return 60 - (rank * 3)  # Top 5: 48, 45
        if rank <= 10:
            return 35 - (rank * 2)  # Top 10: 23-15
        return max(5, 20 - rank)  # Lower ranked
    
    r1_score = rank_to_score(fighter1_rank)
    r2_score = rank_to_score(fighter2_rank)
    
    # Combined rank score (weighted)
    rank_score = (r1_score + r2_score) * RANK_WEIGHT
    
    # Combined popularity score
    pop_score = (fighter1_popularity + fighter2_popularity) * POPULARITY_WEIGHT
    
    return rank_score + pop_score


def is_main_event_worthy(
    fighter1_rank: Optional[int],
    fighter2_rank: Optional[int],
    fighter1_popularity: int,
    fighter2_popularity: int,
    is_title_fight: bool,
) -> bool:
    """
    Determine if a fight is worthy of main event.
    
    Requirements (must meet at least one):
    1. Title fight
    2. Combined popularity >= 120
    3. Both fighters top 3 ranked
    4. One fighter is/was champion (rank 0 or very high popularity)
    
    And must meet minimum:
    - At least one fighter top 5 ranked OR
    - Combined popularity >= 100
    """
    # Title fights always qualify
    if is_title_fight:
        return True
    
    # Check minimum requirements first
    r1_top5 = fighter1_rank is not None and 0 <= fighter1_rank <= 5
    r2_top5 = fighter2_rank is not None and 0 <= fighter2_rank <= 5
    combined_pop = fighter1_popularity + fighter2_popularity
    
    if not (r1_top5 or r2_top5 or combined_pop >= 100):
        return False  # Doesn't meet minimum
    
    # Check qualifying criteria
    # Combined popularity
    if combined_pop >= MAIN_EVENT_REQUIREMENTS["combined_popularity"]:
        return True
    
    # Top 3 clash
    r1_top3 = fighter1_rank is not None and 0 <= fighter1_rank <= 3
    r2_top3 = fighter2_rank is not None and 0 <= fighter2_rank <= 3
    if r1_top3 and r2_top3:
        return True
    
    # Champion involved (rank 0 or popularity 70+)
    is_champ1 = fighter1_rank == 0 or fighter1_popularity >= 70
    is_champ2 = fighter2_rank == 0 or fighter2_popularity >= 70
    if is_champ1 or is_champ2:
        return True
    
    return False


# ============================================================================
# FIGHTER GENERATOR
# ============================================================================

class FighterGenerator:
    """Generates realistic fighters with varied attributes"""
    
    # Ship K4: legacy flat list — superseded by generate_style_for_fighter
    # which uses generation_weight + country bias from styles.py. Kept as
    # reference only; the active generation path no longer reads this list.
    # NOTE: "Brawler" and "Grappler" entries here are not in the canonical
    # 11-style set (core/types.py:FightingStyle) — never re-use this list
    # without remapping those.
    STYLES = ["Striker", "Grappler", "Wrestler", "BJJ Specialist", "Balanced", "Brawler", "Counter Striker", "Pressure Fighter"]
    STANCES = ["Orthodox", "Southpaw", "Switch"]
    
    # Country weights for distribution — sourced from creation_bands register.
    COUNTRY_WEIGHTS = _cb.COUNTRY_WEIGHTS
    
    def __init__(self, starting_year: int = 2025):
        self.starting_year = starting_year
        self.used_names: set = set()
    
    def generate_country(self) -> str:
        """Select a country based on weighted distribution"""
        countries = list(self.COUNTRY_WEIGHTS.keys())
        weights = list(self.COUNTRY_WEIGHTS.values())
        return random.choices(countries, weights=weights, k=1)[0]
    
    def generate_name(self, country: str) -> str:
        """Generate a unique name based on country"""
        
        names_data = COUNTRY_NAMES.get(country, COUNTRY_NAMES["United States"])
        
        for _ in range(_cb.NAME_UNIQUENESS_ATTEMPTS):
            first = random.choice(names_data["first"])
            last = random.choice(names_data["last"])
            full_name = f"{first} {last}"
            
            if full_name not in self.used_names:
                self.used_names.add(full_name)
                return full_name
        
        # Fallback with unique suffix
        first = random.choice(names_data["first"])
        last = random.choice(names_data["last"])
        suffix = str(random.randint(_cb.NAME_FALLBACK_SUFFIX_LO, _cb.NAME_FALLBACK_SUFFIX_HI))
        return f"{first} {last} {suffix}"
    
    # GENERATOR1 PHASE B — LAYERED VARIANCE DECOMPOSITION
    # Per spec §1 (claude/generator1_variety_spec_v0_1.md):
    #   stat = clamp(20, 95,
    #       TIER_CENTER              # shared quality core — one draw
    #     + CLASS_OFFSET[stat]       # weight-class shift (§3)
    #     + FAMILY_OFFSET[family]    # one draw per family, N(0, σ_fam)
    #     + STAT_OFFSET              # one draw per stat, N(0, σ_stat)
    #     + TEMPLATE_MOD[stat])      # §2, only for template fighters
    #
    # Sigmas landed via sigma_sweep_v3.py (Phase B build artifact):
    # σ_tier=8.5, σ_fam=7.5, σ_stat=10.0 (spec provisionals verbatim).
    # Within-tier r-bands measured: cross-family ≈ 0.32, within-family
    # ≈ 0.55, lottery ≈ 0.04, recovery×cardio ≈ 0.37. OVR-drift-per-
    # tier ~5pp — inherent to overlaying 3-layer variance on tier
    # bands with wide centers (32.5..82.5) and clamps 20-95. Filed in
    # Phase B report as banked-not-judged per spec §1a's OVR ±2 gate.
    #
    # Family assignment (Gate 0 mapping, see phase_b/gate0_mapping.md):
    # ATHLETICISM (3): strength, speed, cardio
    # STRIKING (4): boxing, kicks, clinch, accuracy
    # GRAPPLING (6): wrestling, bjj, takedown_defense, top_control,
    #                submissions, clinch_control
    # FIGHT BRAIN (2): iq, composure
    # LOTTERIES (independent draws): chin, heart
    # RECOVERY (independent + weak cardio coupling): recovery
    # Power NOT rolled — inherits from strength via D18 at persist time.
    _PHASE_B_FAMILY_ASSIGN = _cb.PHASE_B_FAMILY_ASSIGN
    _PHASE_B_FAMILIES = ('ATH', 'STK', 'GRP', 'BRN')
    _PHASE_B_LOTTERY_STATS = ('chin', 'heart')
    _PHASE_B_SIGMA_TIER = _cb.PHASE_B_SIGMA_TIER
    _PHASE_B_SIGMA_FAM  = _cb.PHASE_B_SIGMA_FAM
    _PHASE_B_SIGMA_STAT = _cb.PHASE_B_SIGMA_STAT
    _PHASE_B_RECOVERY_COUPLING_K = _cb.PHASE_B_RECOVERY_COUPLING_K  # r(recovery, cardio) ≈ 0.37
    _PHASE_B_TIER_CENTERS = _cb.PHASE_B_TIER_CENTERS
    # Pool mean used for lottery centering (spec §1b: chin+heart are
    # tier-independent).
    _PHASE_B_POOL_MEAN = _cb.PHASE_B_POOL_MEAN

    # CLASS_OFFSETS per spec §3 — linear across the 9 classes.
    # speed/cardio: +6 (lightest) → −6 (heaviest)
    # strength: −6 (lightest) → +8 (heaviest, asymmetric per spec)
    # All other stats: flat (chin flat per §1b; skills flat per §3).
    # Power inherits strength shift via D18 (no separate power offset).
    @classmethod
    def _phase_b_class_offsets(cls, weight_class: str) -> Dict[str, int]:
        try:
            idx = WEIGHT_CLASSES.index(weight_class)
        except (ValueError, IndexError):
            idx = _cb.CLASS_OFFSET_MIDDLE_IDX_DEFAULT  # middleweight-ish default
        n = len(WEIGHT_CLASSES) - 1  # 8 for 9 classes
        if n < 1:
            return {}
        # Linear interpolation: t = 0 at lightest, 1 at heaviest.
        t = idx / n
        speed_off  = int(round(_cb.CLASS_OFFSET_SPEED_LIGHTEST
                                - _cb.CLASS_OFFSET_SPEED_SPAN * t))       # +6 → -6
        cardio_off = int(round(_cb.CLASS_OFFSET_CARDIO_LIGHTEST
                                - _cb.CLASS_OFFSET_CARDIO_SPAN * t))      # +6 → -6
        strength_off = int(round(_cb.CLASS_OFFSET_STRENGTH_LIGHTEST
                                  + _cb.CLASS_OFFSET_STRENGTH_SPAN * t))  # -6 → +8
        return {'speed': speed_off, 'cardio': cardio_off,
                'strength': strength_off}

    # SPECIALIST TEMPLATES per spec §2b — 8 templates.
    # Each entry: name → dict of stat-level mods AND family-level mods.
    # Family mods expand to all stats in that family at gen-time.
    # Magnitudes: spike ++ = +12..+18, + = +6..+10;
    #             dump  −− = −12..−15, − = −6..−10 (applied before clamp).
    # Style implication: name of the fighting_style the template implies
    # (fed to derive_style_from_body).
    # F4 (Van 2026-09-05): Knockout Artist implies 'Striker' —
    # the archetype is one-punch striking KO, not top-position GnP.
    # F7: Glass Cannon's strength_bonus moved out of stat_dumps
    # into stat_mods (it's a spike, not a dump — was a stashed hack).
    # The 8 specialist templates — definition sourced from creation_bands.
    _PHASE_B_TEMPLATES = _cb.PHASE_B_TEMPLATES

    @classmethod
    def _phase_b_pick_template(cls, weight_class: str) -> Optional[str]:
        """12% chance; ×2 pick-weight for class-flavored matches
        per spec §2c. Returns template name or None."""
        if random.random() >= _cb.TEMPLATE_PICK_PROB:
            return None
        try:
            idx = WEIGHT_CLASSES.index(weight_class)
            heavy = idx >= _cb.TEMPLATE_HEAVY_IDX_THRESHOLD  # heaviest 3 classes
            light = idx <= _cb.TEMPLATE_LIGHT_IDX_THRESHOLD  # lightest 3 classes
        except (ValueError, IndexError):
            heavy = light = False
        names = list(cls._PHASE_B_TEMPLATES.keys())
        weights = []
        for n in names:
            w = 1.0
            if heavy and n in ('Knockout Artist', 'Granite Brawler'):
                w = _cb.TEMPLATE_FLAVOR_PICK_WEIGHT
            if light and n in ('Cardio Machine', 'Technician'):
                w = _cb.TEMPLATE_FLAVOR_PICK_WEIGHT
            weights.append(w)
        return random.choices(names, weights=weights, k=1)[0]

    # F2 tier-relative anchor deltas — Van's August "respecting tier
    # caps" ruling. Spike floor = tier_center + SPIKE_ANCHOR_DELTA
    # (capped 95); dump ceiling = tier_center - DUMP_ANCHOR_DELTA
    # (floored 20). Magnitudes remain +12..+18/-12..-15 additive on
    # top; anchors are the FLOOR/CEILING the template guarantees
    # regardless of the base roll.
    # Anchors sized to clear the F2-tightened predicates by wide
    # margin: predicates require +12/-8, anchors set +19/-11 so
    # family-average predicates (which check MEAN of 3 stats) still
    # clear even when only 1-2 stats get the anchor and others sit
    # at the baseline tier_center.
    _PHASE_B_SPIKE_ANCHOR_DELTA = _cb.PHASE_B_SPIKE_ANCHOR_DELTA  # spike ≥ tier_center + 19
    _PHASE_B_DUMP_ANCHOR_DELTA  = _cb.PHASE_B_DUMP_ANCHOR_DELTA   # dump  ≤ tier_center - 11

    @classmethod
    def _phase_b_apply_template(cls, attrs: Dict[str, int],
                                 template_name: str,
                                 tier_center: float,
                                 templates: Optional[Dict] = None,
                                 family_map: Optional[Dict] = None,
                                 clamp_hi: Optional[int] = None
                                 ) -> None:
        """Apply template mods in place BEFORE clamp. F2 tier-relative
        anchoring: spike stats ≥ tier_center + 15; dump stats ≤
        tier_center - 8. Additive mods layer on top where they exceed
        the anchor. Van August ruling: templates respect tier caps —
        a novice-tier Knockout Artist doesn't punch like an elite one.

        C39 DEDUP: `templates` and `family_map` parameters let Phase C
        (canonical-name amateur path) reuse this exact code with the
        canonical template dict + canonical family map. Defaults keep
        Phase B (pro-side) callers unchanged.
        """
        _templates = templates if templates is not None else cls._PHASE_B_TEMPLATES
        _family_map = family_map if family_map is not None else cls._PHASE_B_FAMILY_ASSIGN
        _clamp_hi = clamp_hi if clamp_hi is not None else _cb.STAT_CLAMP_HI
        t = _templates[template_name]

        # Tier-relative anchors
        spike_floor = max(_cb.STAT_CLAMP_LO, min(_clamp_hi, int(round(
            tier_center + cls._PHASE_B_SPIKE_ANCHOR_DELTA))))
        dump_ceiling = max(_cb.STAT_CLAMP_LO, min(_clamp_hi, int(round(
            tier_center - cls._PHASE_B_DUMP_ANCHOR_DELTA))))

        # Stat-level spike mods
        for stat, mod in t.get('stat_mods', {}).items():
            new_val = attrs.get(stat, _cb.TEMPLATE_ATTR_MISSING_DEFAULT) + mod
            if mod > 0:
                new_val = max(new_val, spike_floor)
            attrs[stat] = new_val

        # Stat-level dump mods
        for stat, mod in t.get('stat_dumps', {}).items():
            new_val = attrs.get(stat, _cb.TEMPLATE_ATTR_MISSING_DEFAULT) + mod
            if mod < 0:
                new_val = min(new_val, dump_ceiling)
            attrs[stat] = new_val

        # Family spikes — every stat in family
        for family, mod in t.get('family_mods', {}).items():
            for stat, fam in _family_map.items():
                if fam == family and stat in attrs:
                    new_val = attrs[stat] + mod
                    if mod > 0:
                        new_val = max(new_val, spike_floor)
                    attrs[stat] = new_val

        # Family dumps
        for family, mod in t.get('family_dumps', {}).items():
            for stat, fam in _family_map.items():
                if fam == family and stat in attrs:
                    new_val = attrs[stat] + mod
                    if mod < 0:
                        new_val = min(new_val, dump_ceiling)
                    attrs[stat] = new_val

        # Re-clamp. Amateur path (clamp_hi=95) stays byte-identical: int +
        # [20, 95]. Pro path (clamp_hi=WORLD_STAT_CLAMP_HI=99) keeps floats
        # UNCLAMPED — the curve helper applies BOTH limits exactly once in
        # generate_fighter on the full pre-limit value post-template.
        if _clamp_hi == _cb.WORLD_STAT_CLAMP_HI:
            pass  # pro path: defer both limits to _apply_world_curve
        else:
            for stat in attrs:
                attrs[stat] = max(_cb.STAT_CLAMP_LO, min(_clamp_hi, int(attrs[stat])))

    def generate_attributes(self, tier_mean: float,
                             weight_class: str = "Lightweight") -> Dict[str, float]:
        """GENERATOR1 Phase B — 3-layer variance decomposition per
        spec §1. Returns the 17 PRE-LIMIT stat values as floats (18
        incl. power is set later in generate_fighter). STAT-CURVE1: the
        pro path keeps raw floats; the helper applies the low/high
        limits once in generate_fighter on the full pre-limit value.
        Recovery reads cardio through the OLD hard-99 int limit so its
        own pre-limit value matches pre-state.

        Called by FighterGenerator.generate_fighter, which passes
        tier_mean as a float derived from the fighter's planned rating
        (target_rating). The `weight_class` default of "Lightweight"
        is kept for the unit tests; no production caller relies on it.
        """
        tier_mean = float(tier_mean)
        # World creation + replacement prospects use WORLD_SIGMA_TIER (0).
        # Amateurs still read self._PHASE_B_SIGMA_TIER (= 8.5 via register).
        tier_center = tier_mean + random.gauss(0, _cb.WORLD_SIGMA_TIER)

        # One family-offset draw per family (shared across all stats
        # in that family).
        fam_offsets = {
            f: random.gauss(0, self._PHASE_B_SIGMA_FAM)
            for f in self._PHASE_B_FAMILIES
        }

        # CLASS_OFFSETS per spec §3
        class_offsets = self._phase_b_class_offsets(weight_class)

        # STAT-CURVE1: pro path keeps full pre-limit floats. The helper
        # applies BOTH limits (low floor + 99 cap) exactly once per stat in
        # generate_fighter. Recovery still reads cardio limited the OLD way
        # (hard 99 on the pre-limit cardio) per §1.4, so recovery's own raw
        # is unchanged from pre-state.
        def _hard99_int(v: float) -> int:
            return max(_cb.STAT_CLAMP_LO, min(_cb.WORLD_STAT_CLAMP_HI, int(round(v))))

        attributes: Dict[str, float] = {}

        # 15 family-mapped stats (rolls per spec §1 formula)
        for stat, family in self._PHASE_B_FAMILY_ASSIGN.items():
            v = (tier_center
                 + class_offsets.get(stat, 0)
                 + fam_offsets[family]
                 + random.gauss(0, self._PHASE_B_SIGMA_STAT))
            attributes[stat] = v

        # Chin + heart — blended toward talent with the gift share.
        for stat in self._PHASE_B_LOTTERY_STATS:
            v = (_cb.GIFT_SHARE * tier_mean
                 + (1 - _cb.GIFT_SHARE) * self._PHASE_B_POOL_MEAN
                 + random.gauss(0, self._PHASE_B_SIGMA_STAT))
            attributes[stat] = v

        # Recovery — independent draw + weak cardio coupling. STAT-CURVE1 §1.4:
        # cardio read uses the OLD hard-99 limit so recovery's raw is unchanged.
        _rec = (tier_mean * _cb.RECOVERY_TIER_WEIGHT
                + self._PHASE_B_POOL_MEAN * _cb.RECOVERY_POOL_WEIGHT
                + self._PHASE_B_RECOVERY_COUPLING_K
                    * (_hard99_int(attributes['cardio']) - tier_mean)
                + random.gauss(0, self._PHASE_B_SIGMA_STAT))
        attributes['recovery'] = _rec

        # NOTE: 'power' is rolled in generate_fighter, AFTER templates.
        return attributes
    
    def generate_fighter(
        self,
        weight_class: str,
        skill_tier: str = "average",
        age_range: Tuple[int, int] = (_cb.LEGACY_AGE_LO, _cb.LEGACY_AGE_HI),
        amateur_bonus: int = 0,
        role: Optional[str] = None,
        generational: bool = False,
        creating_path: str = "world_init",
        age: Optional[int] = None,
    ) -> GeneratedFighter:
        """Generate a complete fighter with popularity.

        WORLDGEN-LADDER1: role ∈ {None, "K_EST", "K_RIS", "NON_K"}
        anchors age + rating target + potential band per F1–F6.
        role=None is dead in the production call tree (every
        pro-creation site now passes a role); it is kept so sign_amateur
        and any CLI caller still works.
        """
        country = self.generate_country()
        name = self.generate_name(country)
        # Age by role. K_EST / K_RIS use role-specific bands.
        # NON_K world-creation age is drawn by the caller
        # (generate_fighters) from the ordinary-age distribution and
        # passed in via `age`. Replacement prospects and the role=None
        # legacy path fall back to `age_range`.
        if age is None:
            if role == "K_EST":
                age = random.randint(_cb.K_EST_AGE_LO, _cb.K_EST_AGE_HI)
            elif role == "K_RIS":
                age = random.randint(_cb.K_RIS_AGE_LO, _cb.K_RIS_AGE_HI)
            else:
                age = random.randint(*age_range)

        # Physical stats based on weight class
        weight_range = WEIGHT_CLASS_RANGES[weight_class]
        weight = random.uniform(weight_range[0], weight_range[1])

        # Height correlates with weight class — table sourced from register.
        height_base = _cb.HEIGHT_BASE_BY_CLASS
        height = height_base[weight_class] + random.randint(
            _cb.HEIGHT_NOISE_LO, _cb.HEIGHT_NOISE_HI)
        reach = height + random.randint(_cb.REACH_NOISE_LO, _cb.REACH_NOISE_HI)

        # Talent (planned rating): one bell draw per fighter per role, redrawn
        # if outside the role's limits. The TALENT_BELL table in the register
        # folds in the aim shifts. No coin flip; no 45/30/25 split.
        target_rating: Optional[float] = None
        _bell_role_key: Optional[str] = None
        if role == "K_EST":
            _bell_role_key = "generational" if generational else "established"
        elif role == "K_RIS":
            _bell_role_key = "rising"
        elif role == "NON_K":
            _bell_role_key = "replacement" if creating_path == "replacement_prospect" else "ordinary"
        if _bell_role_key is not None:
            _bm, _bs, _blo, _bhi = _cb.TALENT_BELL[_bell_role_key]
            while True:
                _v = random.gauss(_bm, _bs)
                if _blo <= _v <= _bhi:
                    target_rating = _v
                    break

        # Centre of Phase B's variance: the planned rating when known,
        # the pool mean when there's no plan (role=None callers).
        _tier_mean = float(target_rating) if target_rating is not None else self._PHASE_B_POOL_MEAN

        # GENERATOR1 PHASE B — layered generation per spec §1.
        attributes = self.generate_attributes(_tier_mean, weight_class)

        # PHASE B §2 template layer — 12% of fighters. World creation +
        # replacement prospects clamp template-modified stats to 99.
        template_name = self._phase_b_pick_template(weight_class)
        if template_name:
            _tier_center = _tier_mean
            self._phase_b_apply_template(
                attributes, template_name, _tier_center,
                clamp_hi=_cb.WORLD_STAT_CLAMP_HI)

        # STAT-CURVE1 R2 §1.1 POWER SHIELD — capture strength's post-template
        # pre-limit value NOW and hard-99-clamp it the OLD way. This feeds
        # the power formula below so power's pre-limit value is identical to
        # pre-state regardless of what the curve does to the stored strength.
        _strength_post_template = attributes.get('strength', _cb.PHASE_B_POOL_MEAN)
        _strength_for_power = max(_cb.STAT_CLAMP_LO,
                                   min(_cb.WORLD_STAT_CLAMP_HI,
                                       int(round(_strength_post_template))))

        # STAT-CURVE1 — apply the soft knee EXACTLY ONCE on each stat's
        # full pre-limit value (post-template). After this loop, attrs are
        # ints in [STAT_CLAMP_LO, 99].
        for _stat in list(attributes.keys()):
            attributes[_stat] = _apply_world_curve(attributes[_stat])

        # Working skill_rating = flat mean of generator stats (pre-OVR),
        # used by _canonical_stat_defaults as the fallback for stats a
        # template path might not have filled.
        skill_rating = sum(attributes.values()) // len(attributes)

        # PHASE B §4 — style derived from the build.
        style = self._phase_b_derive_style(
            attributes, template_name, country)
        stance = random.choices(self.STANCES, weights=list(_cb.STANCE_WEIGHTS), k=1)[0]

        # Power rolled once per fighter, AFTER templates, using the rolled
        # strength and three independent dials. No style offset.
        #   power = POWER_STRENGTH_SHARE*strength
        #         + (1 - POWER_STRENGTH_SHARE) * (GIFT_SHARE*talent
        #                                           + (1 - GIFT_SHARE)*pool_mean)
        #         + POWER_CLASS_OFFSET_SHARE*class_strength_offset
        #         + gauss(0, PHASE_B_SIGMA_STAT)
        # Clamped to [POWER_CLAMP_LO, POWER_CLAMP_HI].
        _wc_offsets_for_power = FighterGenerator._phase_b_class_offsets(weight_class)
        _talent_blend = (_cb.GIFT_SHARE * _tier_mean
                         + (1 - _cb.GIFT_SHARE) * _cb.PHASE_B_POOL_MEAN)
        # STAT-CURVE1 R2 §1.1 — read strength through the pre-state hard-99 limit
        # (see _strength_for_power above), so power's pre-limit value is identical
        # to pre-state.
        _power_center = (
            _cb.POWER_STRENGTH_SHARE * _strength_for_power
            + (1 - _cb.POWER_STRENGTH_SHARE) * _talent_blend
            + _cb.POWER_CLASS_OFFSET_SHARE * _wc_offsets_for_power.get('strength', 0)
        )
        # STAT-CURVE1 R2 §1.2 — power's final honours POWER_CLAMP_LO and
        # POWER_CLAMP_HI from the register (the helper takes the two limits
        # as arguments). The soft knee still applies to the raw.
        attributes['power'] = _apply_world_curve(
            _power_center + random.gauss(0, _cb.PHASE_B_SIGMA_STAT),
            lo=_cb.POWER_CLAMP_LO, hi=_cb.POWER_CLAMP_HI)
        # Rating is the game formula on the rolled stats (step 6 rule).
        _landed_stats = _canonical_stat_defaults(
            attributes, sum(attributes.values()) // len(attributes))
        _landed_stats['power'] = int(attributes['power'])
        skill_rating = compute_ovr_from_stats(_landed_stats, style)

        # LADDER1b Stage C — popularity band is picked from the rating the
        # fighter has when creation finishes (Van ruling 2026-12-14). The
        # six TIER_STARTING_POPULARITY bands keep their (lo, hi) values;
        # the T2 mapping decides which band the fighter draws from.
        # Round 2 R1 — replacement prospects keep today's behavior: band
        # from the passed skill_tier. Only world-creation fighters pick
        # band from rating.
        if creating_path == "replacement_prospect":
            popularity = calculate_starting_popularity(skill_tier, amateur_bonus)
        else:
            if skill_rating >= _cb.POP_MAPPING_ELITE_THRESHOLD:
                _pop_tier = "elite"
            elif skill_rating >= _cb.POP_MAPPING_TOP_THRESHOLD:
                _pop_tier = "top"
            elif skill_rating >= _cb.POP_MAPPING_GOOD_THRESHOLD:
                _pop_tier = "good"
            elif skill_rating >= _cb.POP_MAPPING_AVERAGE_THRESHOLD:
                _pop_tier = "average"
            else:
                _pop_tier = "developing"
            popularity = calculate_starting_popularity(_pop_tier, amateur_bonus)

        # Potential — one roll inside the role's band, then
        #   potential = max(roll, rating + 1); if that exceeds the role's cap,
        #   potential = rating + 1.
        if role in ("K_EST", "K_RIS"):
            if generational:
                _pot_roll = random.randint(_cb.K_GEN_POT_LO, _cb.K_GEN_POT_HI)
                _role_pot_cap = _cb.K_GEN_POT_HI
            else:
                _pot_roll = random.randint(_cb.K_NONGEN_POT_LO, _cb.K_NONGEN_POT_HI)
                _role_pot_cap = _cb.K_NONGEN_POT_HI
            potential_ceiling = max(_pot_roll, int(skill_rating) + 1)
            if potential_ceiling > _role_pot_cap:
                potential_ceiling = int(skill_rating) + 1
        elif role == "NON_K":
            # Age-weighted grade pick for the roll band.
            if age <= _cb.NON_K_AGE_YOUNG_BOUND:
                grade_weights = list(_cb.NON_K_GRADE_WEIGHTS_YOUNG)
            elif age <= _cb.NON_K_AGE_MID_BOUND:
                grade_weights = list(_cb.NON_K_GRADE_WEIGHTS_MID)
            else:
                grade_weights = list(_cb.NON_K_GRADE_WEIGHTS_OLD)
            grade_bands = list(_cb.NON_K_GRADE_BANDS)
            ceil_min, ceil_max = random.choices(
                grade_bands, weights=grade_weights, k=1)[0]
            _pot_roll = random.randint(ceil_min, ceil_max)
            potential_ceiling = max(_pot_roll, int(skill_rating) + 1)
            if potential_ceiling > _cb.NON_K_POTENTIAL_CAP:
                potential_ceiling = int(skill_rating) + 1
        else:
            # role is None: the legacy age-weighted path.
            if age <= _cb.NON_K_AGE_YOUNG_BOUND:
                grade_weights = list(_cb.NON_K_GRADE_WEIGHTS_YOUNG)
            elif age <= _cb.NON_K_AGE_MID_BOUND:
                grade_weights = list(_cb.NON_K_GRADE_WEIGHTS_MID)
            else:
                grade_weights = list(_cb.NON_K_GRADE_WEIGHTS_OLD)
            grade_bands = list(_cb.LEGACY_GRADE_BANDS)
            ceil_min, ceil_max = random.choices(
                grade_bands, weights=grade_weights, k=1)[0]
            potential_ceiling = max(
                random.randint(ceil_min, ceil_max), skill_rating + _cb.LEGACY_POT_FLOOR_ABOVE_RATING)
            potential_ceiling = min(_cb.LEGACY_POTENTIAL_CAP, potential_ceiling)

        gf = GeneratedFighter(
            fighter_id=str(uuid.uuid4())[:_cb.FIGHTER_ID_SLICE_LEN],
            name=name,
            country=country,
            weight_class=weight_class,
            age=age,
            height=height,
            reach=reach,
            weight=round(weight, 1),
            attributes=attributes,
            style=style,
            stance=stance,
            skill_rating=int(skill_rating),
            skill_tier="",
            potential_ceiling=int(potential_ceiling),
            popularity=popularity,
            template_name=template_name,
            role=role,
            generational=generational,
            target_rating=target_rating,
            creating_path=creating_path,
        )
        # PHASE B §5 VALIDATION INVARIANT (100% pass gate).
        self._phase_b_validate_fighter(gf)
        return gf

    # PHASE B §4 STYLE DERIVATION
    @classmethod
    def _phase_b_derive_style(cls, attrs: Dict[str, int],
                               template_name: Optional[str],
                               country: str,
                               templates: Optional[Dict] = None,
                               key_map: Optional[Dict] = None) -> str:
        """Style comes from the body. Template fighters get the
        template's implied style; others get argmax over family
        scores + signature stats. Country/camp are tiebreak only.

        C39 DEDUP: `templates` + `key_map` parameters let Phase C
        (canonical-name amateur path) reuse this exact code with the
        canonical template dict + a legacy→canonical stat-name map.
        Defaults keep Phase B (pro-side) callers unchanged.
        `_r(logical)` is the read helper: it consults key_map to
        translate legacy stat names to canonical, falling back to the
        legacy name if the canonical isn't present. One source of
        truth for style scoring coefficients, signature stats,
        country-bias table, and Balanced gap-detection thresholds.
        """
        _templates = templates if templates is not None else cls._PHASE_B_TEMPLATES
        _key_map = key_map or {}
        if template_name and template_name in _templates:
            return _templates[template_name]['style']

        def _r(logical: str, default: int = _cb.DERIVE_STYLE_DEFAULT_STAT) -> int:
            """Read `logical` stat. If key_map maps it to canonical,
            try canonical first, then fall through to the legacy
            name so Phase B keeps working with default `_key_map={}`."""
            canonical = _key_map.get(logical)
            if canonical is not None:
                return attrs.get(canonical, attrs.get(logical, default))
            return attrs.get(logical, default)

        # Non-template: score each style by its signature stats.
        # Style→signature-attr mapping mirrors GENERATOR1 Phase 1
        # census T3's style_signature dict (extended with more
        # granularity for tie-breaking).
        # Scoring table sourced from creation_bands register
        # (_cb.STYLE_SCORING). Each style lists its own stats and
        # weights; no coefficient is shared between styles.
        scores = {
            style: sum(_r(stat) * weight for stat, weight in rows)
            for style, rows in _cb.STYLE_SCORING.items()
        }

        # Country bias — apply as SMALL tiebreak flavor only (+3-5%
        # boost to country-favored style if it's already competitive).
        # This preserves the "regional character on ambiguous bodies"
        # spec §4 promise without letting country override the body.
        # Country→favored-style table sourced from creation_bands.
        favored = _cb.COUNTRY_STYLE_BIAS.get(country)
        if favored and favored in scores:
            scores[favored] *= _cb.COUNTRY_BIAS_MULTIPLIER  # +5% flavor kick, small

        # F3 BALANCED gap-detection (Van's ruling that Balanced is a
        # decision, not accident): well-rounded fighters lack a
        # specialty. Compute the top style's score AND second-place's;
        # if the top isn't meaningfully ahead (gap < GAP_THRESHOLD)
        # AND all four family means are within TIGHT_BAND of each
        # other, the fighter is genuinely well-rounded → Balanced.
        # BALANCED_GAP_THRESHOLD picked via measurement to hit
        # 5-10% pool (see f3_balanced_verify.py).
        sorted_scores = sorted(scores.values(), reverse=True)
        top_score = sorted_scores[0]
        second_score = sorted_scores[1] if len(sorted_scores) > 1 else 0

        # Family means (approximate). Stat values read through _r() so the
        # amateur (canonical-name) delegate still works via its key_map.
        ath_mean = (_r('strength') + _r('speed') + _r('cardio')) / _cb.STYLE_FAM_DIV_ATH
        stk_mean = (_r('boxing') + _r('kicks') + _r('clinch') + _r('accuracy')) / _cb.STYLE_FAM_DIV_STK
        grp_mean = (_r('wrestling') + _r('bjj') + _r('takedown_defense') + _r('top_control')
                    + _r('submissions') + _r('clinch_control')) / _cb.STYLE_FAM_DIV_GRP
        brn_mean = (_r('iq') + _r('composure')) / _cb.STYLE_FAM_DIV_BRN
        family_means = [ath_mean, stk_mean, grp_mean, brn_mean]
        family_spread = max(family_means) - min(family_means)

        # Balanced if: top-vs-second gap is small AND families are
        # tight AND top signature stat isn't a spike (< 65).
        # These three conditions together define "well-rounded".
        BALANCED_GAP_PCT = _cb.BALANCED_GAP_PCT    # top < second × 1.08 (loosened for 5-10% target)
        BALANCED_FAM_BAND = _cb.BALANCED_FAM_BAND  # family means within 12pt
        BALANCED_SIG_CAP = _cb.BALANCED_SIG_CAP    # top style's signature not a spike
        top_style = max(scores.items(), key=lambda kv: kv[1])[0]
        # Per-style signature stat lookup — table sourced from creation_bands.
        _sig_stat_name = _cb.STYLE_TOP_SIGNATURE_MAP.get(top_style)
        top_sig_val = _r(_sig_stat_name) if _sig_stat_name is not None else 0
        gap_close = second_score > 0 and top_score <= second_score * (1 + BALANCED_GAP_PCT)
        fams_tight = family_spread <= BALANCED_FAM_BAND
        sig_not_spike = top_sig_val < BALANCED_SIG_CAP
        if gap_close and fams_tight and sig_not_spike:
            return 'Balanced'

        return top_style

    # PHASE B §5 VALIDATION INVARIANT — F2 tier-relative rewrite.
    # Predicates now reference tier_center (passed as second arg)
    # so an elite Knockout Artist needs strength ≥ elite_tier+10 and
    # a novice one needs strength ≥ novice_tier+10 — proportional
    # to their quality band. Discriminates against non-template
    # fighters (measured false-positive rate <5% target).
    #
    # Anchor: SPIKE requires ≥ tier_center + 10 (below the +15
    # spike-floor from _apply_template so a moderate roll clears);
    # DUMP requires ≤ tier_center - 5 (below the -8 dump-ceiling).
    # The +10/-5 predicate deltas are narrower than the +15/-8 apply
    # deltas because the +15 floor is a GUARANTEE at gen-time but
    # additive roll noise can push the stat DOWN slightly under
    # some clamp paths; predicate needs the wider band.
    # F2 predicates tightened after gates_bis measurement: initial
    # +10/+5 deltas produced 5-36% FP on non-template fighters.
    # Tightened to +12 single-stat spike / +8 family-average / -8 dump.
    # This drops FP to <5% for discriminating identity. Anchors in
    # _apply_template stay +15/-8 (guarantee spikes clear predicates
    # with margin); predicates are the STRICTER identity test.
    # Per-template identity predicates — definition sourced from creation_bands.
    _PHASE_B_TEMPLATE_INVARIANTS = _cb.PHASE_B_TEMPLATE_INVARIANTS

    @classmethod
    def _phase_b_validate_fighter(cls, gf: 'GeneratedFighter') -> None:
        """Assert every stored trait matches a stats predicate.
        Currently only KIND 1 identity traits (template names) are
        stored at generation. Tier-relative predicates (F2) reference
        tier_center so the invariant holds across the quality range."""
        tn = getattr(gf, 'template_name', None)
        if tn is None:
            return
        pred = cls._PHASE_B_TEMPLATE_INVARIANTS.get(tn)
        if pred is None:
            return
        # Read the planned rating, not any slot label.
        _tr = getattr(gf, "target_rating", None)
        tc = float(_tr) if _tr is not None else cls._PHASE_B_POOL_MEAN
        if not pred(gf.attributes, tc):
            # Non-fatal: harness inspects the flag rather than crash
            setattr(gf, '_phase_b_invariant_violated', True)

    # ========================================================================
    # GENERATOR1 PHASE C — AMATEUR LAYERED GENERATION (canonical names)
    # ========================================================================
    # Amateur pipeline reuses Phase B's 3-layer variance decomposition
    # under CANONICAL pro-side stat names (no remap debt). All 19
    # canonical stats produced by generation; pure transfer at
    # graduation for post-Phase-C amateurs.
    #
    # C39 DEDUP (Van fe/fi-lesson ruling): NO cloned tables. Amateur
    # templates + family map are DERIVED programmatically from Phase B
    # via _LEGACY_TO_CANONICAL. `_phase_b_apply_template` and
    # `_phase_b_derive_style` take `templates`/`family_map`/`key_map`
    # parameters; Phase C is a thin delegate — template magnitudes,
    # style scorer coefficients, and Balanced thresholds all defined
    # exactly once in Phase B. Personality distribution single-sourced
    # from _PERSONALITIES_WEIGHTED at world_init._simulate_history_and_populate.

    # LEGACY→CANONICAL stat-name translation (single source of truth).
    # Phase B uses non-canonical names for 5 stats (wrestling, bjj,
    # clinch, accuracy, iq); the pro persist path applies this same
    # remap at world_init:3090 `_canonical_remap`.
    _LEGACY_TO_CANONICAL = {
        'wrestling': 'takedowns',
        'bjj':       'guard',
        'clinch':    'clinch_striking',
        'accuracy':  'striking_defense',
        'iq':        'fight_iq',
    }

    # Canonical family map — mechanically DERIVED from _PHASE_B_FAMILY_ASSIGN
    # via _LEGACY_TO_CANONICAL. Only the KEY changes; family membership
    # stays byte-identical to Phase B. Built with imperative for-loop
    # because Python dict-comp class-scope doesn't see sibling attrs.
    _PHASE_C_FAMILY_ASSIGN = {}
    for _stat, _fam in _PHASE_B_FAMILY_ASSIGN.items():
        _PHASE_C_FAMILY_ASSIGN[_LEGACY_TO_CANONICAL.get(_stat, _stat)] = _fam
    del _stat, _fam
    _PHASE_C_LOTTERY_STATS = _PHASE_B_LOTTERY_STATS

    # Amateur tier centers per potential grade. Van RATIFIED
    # 2026-09-05: amateurs sit below pro tiers.
    _PHASE_C_AMATEUR_TIER_CENTERS = {
        "Elite":   52.5,  # top amateur ≈ average pro
        "High":    45.0,
        "Average": 38.0,
        "Limited": 32.0,
        "Low":     27.0,
    }

    # Canonical templates DERIVED mechanically from _PHASE_B_TEMPLATES
    # via _LEGACY_TO_CANONICAL. Style label, magnitudes, and family
    # spikes are byte-identical to pro-side; only stat_mods/stat_dumps
    # KEYS get remapped. This kills the class of drift where a Phase B
    # template tune wouldn't reach amateurs (or vice versa) — one
    # place to change means both sides move together.
    _PHASE_C_TEMPLATES = {}
    for _tname, _t in _PHASE_B_TEMPLATES.items():
        _new_stat_mods = {}
        for _k, _v in _t.get('stat_mods', {}).items():
            _new_stat_mods[_LEGACY_TO_CANONICAL.get(_k, _k)] = _v
        _new_stat_dumps = {}
        for _k, _v in _t.get('stat_dumps', {}).items():
            _new_stat_dumps[_LEGACY_TO_CANONICAL.get(_k, _k)] = _v
        _PHASE_C_TEMPLATES[_tname] = {
            'stat_mods':    _new_stat_mods,
            'stat_dumps':   _new_stat_dumps,
            'family_mods':  dict(_t.get('family_mods', {})),
            'family_dumps': dict(_t.get('family_dumps', {})),
            'style':        _t['style'],  # <-- same style label both sides
        }
    del _tname, _t, _new_stat_mods, _new_stat_dumps, _k, _v

    @classmethod
    def _phase_c_pick_template(cls, weight_class: str) -> Optional[str]:
        """Delegate to Phase B's pick logic — the template names are
        identical (derived from same Phase B dict), so pick weighting
        is single-sourced too."""
        return cls._phase_b_pick_template(weight_class)

    @classmethod
    def _phase_c_apply_template(cls, attrs: Dict[str, int],
                                template_name: str,
                                tier_center: float) -> None:
        """C39 DEDUP: thin delegate to _phase_b_apply_template, passing
        the canonical templates + canonical family map. All template
        magnitudes and anchor deltas defined exactly once in Phase B."""
        cls._phase_b_apply_template(
            attrs, template_name, tier_center,
            templates=cls._PHASE_C_TEMPLATES,
            family_map=cls._PHASE_C_FAMILY_ASSIGN,
        )

    @classmethod
    def _phase_c_derive_style(cls, attrs: Dict[str, int],
                              template_name: Optional[str],
                              country: str) -> str:
        """C39 DEDUP: thin delegate to _phase_b_derive_style. Passes
        the canonical templates + _LEGACY_TO_CANONICAL key_map so the
        Phase B scorer reads amateur canonical stat names. Style
        coefficients + country-bias table + Balanced thresholds all
        defined exactly once in Phase B."""
        return cls._phase_b_derive_style(
            attrs, template_name, country,
            templates=cls._PHASE_C_TEMPLATES,
            key_map=cls._LEGACY_TO_CANONICAL,
        )

    @classmethod
    def generate_amateur_attributes_canonical(
            cls, potential_grade: str, weight_class: str,
            country: str = "United States"
    ) -> Tuple[Dict[str, int], str, Optional[str]]:
        """PHASE C — amateur roll under canonical names.

        3-layer variance decomposition (tier center + family offset +
        stat offset), class offsets (speed/cardio/strength linear),
        chin+heart lottery, recovery×cardio coupling, power via D18.
        12% specialist template layer. Style derived from body.

        Returns (attrs_19, style, template_name).
        """
        # Layer 1 — tier center. potential_grade → tier center.
        # Same gaussian-vs-uniform shape as Phase B (drift accepted
        # per Phase B F1 ruling).
        tier_mean = cls._PHASE_C_AMATEUR_TIER_CENTERS.get(
            potential_grade, 42.0)
        tier_center = tier_mean + random.gauss(0, cls._PHASE_B_SIGMA_TIER)

        # Layer 2 — one family offset draw per family (shared across
        # stats in that family).
        fam_offsets = {
            f: random.gauss(0, cls._PHASE_B_SIGMA_FAM)
            for f in cls._PHASE_B_FAMILIES
        }
        # Class offsets on physical stats (speed/cardio/strength).
        class_offsets = cls._phase_b_class_offsets(weight_class)

        # Layer 3 — per-stat offset. Rolled once per stat.
        attrs: Dict[str, int] = {}
        def _clamp(v):
            return max(20, min(95, int(round(v))))
        for stat, family in cls._PHASE_C_FAMILY_ASSIGN.items():
            base = (tier_center
                    + fam_offsets[family]
                    + class_offsets.get(stat, 0)
                    + random.gauss(0, cls._PHASE_B_SIGMA_STAT))
            attrs[stat] = _clamp(base)

        # Lotteries — chin, heart independent of tier
        for stat in cls._PHASE_C_LOTTERY_STATS:
            base = (cls._PHASE_B_POOL_MEAN
                    + random.gauss(0, cls._PHASE_B_SIGMA_STAT))
            attrs[stat] = _clamp(base)

        # Recovery — coupled to cardio (r ≈ 0.37)
        rec_base = (tier_center * 0.5 + cls._PHASE_B_POOL_MEAN * 0.5
                    + cls._PHASE_B_RECOVERY_COUPLING_K
                    * (attrs['cardio'] - tier_center)
                    + random.gauss(0, cls._PHASE_B_SIGMA_STAT))
        attrs['recovery'] = _clamp(rec_base)

        # Template layer — 12% chance
        template_name = cls._phase_c_pick_template(weight_class)
        if template_name:
            cls._phase_c_apply_template(attrs, template_name, tier_mean)

        # Power inherits from strength via D18 offset (populated at
        # generation time here, not deferred to persist as in Phase B).
        try:
            from core.types import POWER_STYLE_OFFSET  # type: ignore
        except Exception:
            POWER_STYLE_OFFSET = {}
        # Style derived from body — needed before power for the
        # POWER_STYLE_OFFSET lookup.
        style = cls._phase_c_derive_style(attrs, template_name, country)
        pw_off = int(POWER_STYLE_OFFSET.get(style, 0))
        attrs['power'] = _clamp(
            attrs['strength'] + pw_off + random.randint(-8, 8))

        return attrs, style, template_name


# ============================================================================
# CAMP GENERATOR
# ============================================================================

class CampGenerator:
    """Generates AI training camps"""
    
    TIER_DISTRIBUTION = {
        "GARAGE": 20,
        "LOCAL": 35,
        "REGIONAL": 25,
        "NATIONAL": 15,
        "ELITE": 5,
    }
    
    TIER_STATS = {
        "GARAGE": {"reputation": (10, 30), "balance": (5000, 20000), "fighters": (1, 3)},
        "LOCAL": {"reputation": (20, 45), "balance": (15000, 50000), "fighters": (2, 5)},
        "REGIONAL": {"reputation": (40, 65), "balance": (40000, 150000), "fighters": (4, 7)},
        "NATIONAL": {"reputation": (60, 85), "balance": (100000, 500000), "fighters": (6, 10)},
        "ELITE": {"reputation": (80, 100), "balance": (300000, 2000000), "fighters": (10, 15)},
    }
    
    # Locations by tier
    LOCATIONS = {
        "ELITE": ["Las Vegas, NV", "Miami, FL", "Los Angeles, CA", "New York, NY", "Albuquerque, NM"],
        "NATIONAL": ["Denver, CO", "San Diego, CA", "Dallas, TX", "Chicago, IL", "Phoenix, AZ", "Sacramento, CA"],
        "REGIONAL": ["Portland, OR", "Seattle, WA", "Austin, TX", "Atlanta, GA", "Boston, MA", "Philadelphia, PA"],
        "LOCAL": ["Fresno, CA", "Tulsa, OK", "Milwaukee, WI", "Omaha, NE", "Boise, ID", "Salt Lake City, UT"],
        "GARAGE": ["Bakersfield, CA", "Stockton, CA", "Lubbock, TX", "Fargo, ND", "Reno, NV", "Tucson, AZ"],
    }
    
    def __init__(self):
        self.used_names: set = set()
    
    def generate_name(self) -> str:
        """Generate a unique camp name"""
        for _ in range(100):
            prefix = random.choice(CAMP_PREFIXES)
            suffix = random.choice(CAMP_SUFFIXES)
            name = f"{prefix} {suffix}"
            
            if name not in self.used_names:
                self.used_names.add(name)
                return name
        
        # Fallback
        return f"Fight Team {random.randint(100, 999)}"
    
    def generate_camp(self, tier: Optional[str] = None) -> GeneratedCamp:
        """Generate a training camp"""
        
        if not tier:
            tiers = list(self.TIER_DISTRIBUTION.keys())
            weights = list(self.TIER_DISTRIBUTION.values())
            tier = random.choices(tiers, weights=weights, k=1)[0]
        
        stats = self.TIER_STATS[tier]
        
        return GeneratedCamp(
            camp_id=str(uuid.uuid4())[:8],
            name=self.generate_name(),
            location=random.choice(self.LOCATIONS[tier]),
            tier=tier,
            reputation=random.randint(*stats["reputation"]),
            balance=random.randint(*stats["balance"]),
        )


# ============================================================================
# HISTORY SIMULATOR (Event-Based)
# ============================================================================

# CHAMP-NO-NONTITLE1 BUILD (Van, 2026-12-22 ruling): in the simulated
# starting year, a reigning champion is not booked into a non-title fight.
# With SIM_CHAMP_NO_NONTITLE = False the old path (prelims and
# early_prelims may pick a champion as f1 and resolve to a non-title
# fight) runs exactly. Live booking is untouched.
SIM_CHAMP_NO_NONTITLE = True
# Counter: how many prelims/early_prelims candidates were turned away
# because they held a belt. Reset on each HistorySimulator run via
# HistorySimulator.__init__ (per-instance). Module-level kept for the
# switch; the counter is per-instance so multiple harness seeds keep
# their own count.

class HistorySimulator:
    """
    Simulates years of fight history with ACTUAL EVENTS.
    
    Creates Cage Dynasty 1, 2, etc. with proper card structure.
    Each event has Main Event, Co-Main, Main Card, Prelims, Early Prelims.
    
    Fight history is saved to each fighter for viewing in their profile.
    """
    
    # Fallback finish rates if simple simulation is used
    FINISH_METHODS = {
        "KO": 18,
        "TKO": 22,
        "SUB": 20,
        "DEC": 35,
        "SPLIT": 5,
    }
    
    # Events per week (UFC averages about 1 per week)
    EVENTS_PER_WEEK = 1
    FIGHTS_PER_EVENT = (10, 14)  # Min, max fights per card
    
    def __init__(
        self,
        fighters: Dict[str, GeneratedFighter],
        use_full_engine: bool = True,
        camps: Optional[Dict[str, "GeneratedCamp"]] = None,
        fighter_gen: Optional["FighterGenerator"] = None,
    ):
        """
        Initialize history simulator.

        Args:
            fighters: Dictionary of generated fighters
            use_full_engine: If True, use full fight engine for realistic results
            camps: Optional camps dict (enables prospect camp placement during sim)
            fighter_gen: Optional FighterGenerator (enables prospect spawning during sim)
        """
        self.fighters = fighters
        self.camps = camps or {}
        self.fighter_gen = fighter_gen
        self.fight_history: List[SimulatedFight] = []
        self.events: List[SimulatedEvent] = []
        self.title_holders: Dict[str, str] = {}  # weight_class -> fighter_id
        self.use_full_engine = use_full_engine and FULL_ENGINE_AVAILABLE

        # Belt history tracking
        self.belt_history = BeltHistory()

        # Track event numbering
        self.next_event_number = 1

        # Track fighter cooldowns (weeks since last fight)
        self.fighter_last_fight: Dict[str, int] = {}  # fighter_id -> week_number

        # Rankings cache
        self.division_rankings: Dict[str, List[Tuple[str, int]]] = {}  # wc -> [(fighter_id, rank)]

        # CHAMP-NO-NONTITLE1 counter: how many times a champion was
        # turned away from a non-title prelim/early-prelim slot. Read
        # by gates; always allocated so attribute access is safe even
        # when the switch is off.
        self._champ_nontitle_blocked: int = 0

        # Aging-during-sim
        self.aging_system: Optional[AgingSystem] = AgingSystem() if AGING_AVAILABLE else None
        self.vacant_divisions: Set[str] = set()
        self.retirement_count: int = 0
        self.replacement_count: int = 0
        self.champion_retirement_count: int = 0

        # Rivalry-during-sim (Ship #25)
        self.rivalry_seeded_count: int = 0
        self.rivalry_failed_count: int = 0

        # PREGEN-YEARLY-AWARDS1: yearly awards emitted at week % 52 == 0
        # during history sim. Same shape as bridge._yearly_awards; captured
        # off _history_sim at end of world-init and extended onto the bridge.
        self.yearly_awards: List[Dict[str, Any]] = []

        # Next-bookable week per fighter; populated after each sim fight so the sim honours the live cooldown + lead-time rules.
        self._next_bookable: Dict[str, int] = {}
        # Next week each fighter may fight counting rest only (no notice period); this is the value handed to the live game when the simulated year ends.
        self._next_bookable_cd_only: Dict[str, int] = {}
        # Bridge handle, set by WorldInitializer before simulate_history so the sim can call the live lead-time rule.
        self._bridge = None

    def crown_initial_champions(self) -> None:
        """
        Crown inaugural champions for each division.
        
        Selects the highest-rated fighter in each division as the starting champion.
        This should be called before simulating fight history.
        """
        for weight_class in WEIGHT_CLASSES:
            # Get all fighters in this division
            division_fighters = [
                f for f in self.fighters.values() 
                if f.weight_class == weight_class
            ]
            
            if not division_fighters:
                continue
            
            # Sort by skill rating (highest first)
            division_fighters.sort(key=lambda f: (f.skill_rating, f.popularity), reverse=True)
            
            # Crown the best fighter as inaugural champion
            champion = division_fighters[0]
            champion.is_champion = True
            champion.ranking = 0
            
            # Track in title_holders
            self.title_holders[weight_class] = champion.fighter_id
            
            # Record in belt history. Event name slots into Cage Dynasty
            # universe; won_method keeps "Inaugural" substring so
            # champions.html:96 branch detects inaugural reigns.
            _founding_event = f"Cage Dynasty Founding — {weight_class} Championship"
            self.belt_history.crown_initial_champion(
                fighter_id=champion.fighter_id,
                fighter_name=champion.name,
                weight_class=weight_class,
                week=0,
                event_name=_founding_event,
                won_method="Inaugural Crown",
            )

            # Synthetic fight_history entry — the inaugural crowning
            # was previously metadata-only on the BeltReign and never
            # appeared on the champion's personal timeline. Adds a
            # tombstone-style record so the profile shows the moment.
            champion.fight_history.append({
                "event_name":     _founding_event,
                "event_number":   0,
                "opponent_id":    None,
                "opponent_name":  "—",
                "result":         "W",
                "method":         "Inaugural Crown",
                "round":          None,
                "was_title_fight": True,
                "weight_class":   weight_class,
                "week":           0,
            })

            # Give champion a popularity boost
            champion.popularity = min(100, champion.popularity + random.randint(15, 25))
    
    def _fighter_to_attributes(self, fighter: GeneratedFighter) -> Optional[Any]:
        """Convert GeneratedFighter to FighterAttributes for the full engine.

        PREGEN-FULL-ENGINE-FIX1: kwargs mapped to the web engine's canonical
        field names. The prior version was written against the CLI's older
        17-attribute API (wrestling / bjj / clinch / submission_defense) and
        would silently throw TypeError under the web engine — every
        construction returning None and pre-gen falling back to
        simulate_fight_simple. Even with FULL_ENGINE_AVAILABLE=True after the
        shim, without this mapping pre-gen would still be coin-flipping.

        Canonical remap (world_init.generate_attributes → web FighterAttributes):
          wrestling         → takedowns
          bjj               → guard  (submissions passed separately)
          clinch            → clinch_striking  (clinch_control passed separately)
          submission_defense → dropped (no such field on web engine)
        Plus new pass-throughs: submissions, top_control, clinch_control, heart.
        """
        if not FULL_ENGINE_AVAILABLE:
            return None

        _rating = fighter.skill_rating
        try:
            # P3-4d: power passthrough with strength-derived fallback
            # (matches load-time derivation shape at game_bridge.
            # _a_power_derived — fighters generated by pre-C23
            # world_init.generate_attributes DO have a 'power' key at
            # generate_attributes:1001, but the fallback keeps a legacy
            # attributes dict without power viable via strength).
            _pow_val = fighter.attributes.get(
                "power", fighter.attributes.get("strength", 65))
            # STYLE1 ONE-JUDGE: convert fighter.style (string) to the engine's
            # FightingStyle enum via the bridge's _STYLE_MAP. A fighter with
            # no style passes None. An unmapped label passes through raw.
            # No inner try/except — any failure here reaches the existing
            # outer handler at the enclosing `except Exception as _fa_e:`.
            _sj_style_raw = getattr(fighter, 'style', None)
            if _sj_style_raw is None:
                _sj_style_val = None
            else:
                from game_bridge import GameBridge as _SJ_GB
                _sj_style_key = _SJ_GB._STYLE_MAP.get(_sj_style_raw)
                if _sj_style_key is not None:
                    from core.types import FightingStyle as _SJ_FS
                    _sj_style_val = _SJ_FS[_sj_style_key]
                else:
                    _sj_style_val = _sj_style_raw
            # WORLDGEN-LADDER1: shared with the target-rating gate via
            # _canonical_stat_defaults (18 of 19 stats + defaults).
            _stats = _canonical_stat_defaults(fighter.attributes, _rating)
            _stats["power"] = _pow_val
            attrs = FighterAttributes(
                fighter_id=fighter.fighter_id,
                name=fighter.name,
                **_stats,
                # STYLE1 ONE-JUDGE: pass the stored label to the engine.
                fighting_style=_sj_style_val,
            )
            return attrs
        except Exception as _fa_e:
            # PREGEN-FULL-ENGINE-FIX1: was silent (`except Exception: return None`).
            # That silence let a kwarg mismatch keep pre-gen in the coin-flip
            # fallback engine invisibly. Any exception here means the engine
            # would still be a placebo — surface it.
            import sys as _sys
            print(f"🚨 world_init._fighter_to_attributes FAILED for "
                  f"{fighter.name} ({fighter.fighter_id}): "
                  f"{type(_fa_e).__name__}: {_fa_e}", file=_sys.stderr)
            print(f"🚨   → this fight will fall back to simulate_fight_simple; "
                  f"if this fires repeatedly, PRE-GEN IS STILL COIN-FLIPPING "
                  f"regardless of the shim's success line.", file=_sys.stderr)
            return None
    
    def simulate_fight_full_engine(
        self,
        fighter1_id: str,
        fighter2_id: str,
        is_title_fight: bool = False
    ) -> Tuple[Optional[str], Optional[str], str, int, str]:
        """
        Simulate fight using full engine (no commentary generation).

        Returns: (winner_id, loser_id, method, round_ended, specialty_method)
        or (None, None, "", 0, "") on error.

        FINISH-DETAIL-PERSIST: added specialty_method (5th tuple element).
        result.method from the raw engine already carries the specialty label
        ("Submission (armbar)" / "KO (Head Kick)"). Preserve it via
        canonical_specialty_method (normalizes "Submission" prefix → "SUB")
        BEFORE the substring collapse below discards it.
        """
        if not FULL_ENGINE_AVAILABLE:
            return None, None, "", 0, ""

        f1 = self.fighters[fighter1_id]
        f2 = self.fighters[fighter2_id]

        f1_attrs = self._fighter_to_attributes(f1)
        f2_attrs = self._fighter_to_attributes(f2)

        if not f1_attrs or not f2_attrs:
            return None, None, "", 0, ""

        try:
            # Configure fight (no commentary needed for history)
            config = FightConfig.championship_fight() if is_title_fight else FightConfig.standard_fight()

            # P3-2 CONSOLIDATION: route pre-gen through fi (the surviving
            # chassis). rounds is passed to match config.scheduled_rounds
            # so fi's :2096 `if rounds == 5: config.scheduled_rounds = 5`
            # override is a no-op. Explicit `config=` reaches LIVE_PLAY
            # directly (P3-2b three-path probe) — the bundle path (which
            # would require a bridge-with-gamestate and adds pre-fight
            # RNG cost from cut/style/coach assemblies pre-gen doesn't
            # need) is deliberately NOT used here.
            _rounds = 5 if is_title_fight else 3
            result = engine_simulate_narrated_fight(
                f1_attrs, f2_attrs,
                rounds=_rounds,
                config=config,
            )

            # FINISH-DETAIL-PERSIST: capture the specialty label BEFORE collapse.
            # fi's NarratedFightResult separates method + sub_type (bare
            # "Submission" + "armbar"); canonical_specialty_method accepts
            # sub_type as its second arg and reconstructs "SUB (armbar)".
            # fe's raw "Submission (armbar)" all-in-one form is also handled
            # by the same canonicalizer for the fallback path below.
            from awards import canonical_specialty_method
            specialty = canonical_specialty_method(
                result.method or "",
                getattr(result, "sub_type", "") or "",
            )

            # Extract collapsed method for existing consumers
            method = result.method
            # RIVALRY-EARNED1 — capture raw decision type before collapse.
            self._last_decision_type = (
                getattr(result, 'decision_type', None) or '').lower() or 'none'
            if "KO" in method and "TKO" not in method:
                method = "KO"
            elif "TKO" in method:
                method = "TKO"
            elif "Submission" in method:
                method = "SUB"
            elif "Decision" in method:
                if "Split" in method:
                    method = "SPLIT"
                else:
                    method = "DEC"
            elif method == "Draw":
                method = "DRAW"
            else:
                method = "DEC"

            # Determine winner/loser
            if result.winner_id == fighter1_id:
                winner_id, loser_id = fighter1_id, fighter2_id
            else:
                winner_id, loser_id = fighter2_id, fighter1_id

            round_ended = result.finish_round if result.finish_round else 3

            return winner_id, loser_id, method, round_ended, specialty

        except Exception:
            return None, None, "", 0, ""
    
    def simulate_fight_simple(
        self,
        fighter1_id: str,
        fighter2_id: str
    ) -> Tuple[str, str, str, int, str]:
        """Simple probability-based fight simulation (fast fallback).

        FINISH-DETAIL-PERSIST: returns 5-tuple to match simulate_fight_full_engine.
        The simple engine has no specialty vocabulary, so specialty_method equals
        the bare method — a downgrade from full-engine specialty but honest about
        what data is available on this fallback path.
        """
        
        f1 = self.fighters[fighter1_id]
        f2 = self.fighters[fighter2_id]
        
        # Calculate win probability based on skill ratings
        skill_diff = f1.skill_rating - f2.skill_rating
        f1_win_prob = 0.5 + (skill_diff / 100)
        f1_win_prob = max(0.2, min(0.8, f1_win_prob))
        
        # Add some randomness for upsets
        if random.random() < 0.1:
            f1_win_prob = 1 - f1_win_prob
        
        # Determine winner
        if random.random() < f1_win_prob:
            winner_id, loser_id = fighter1_id, fighter2_id
        else:
            winner_id, loser_id = fighter2_id, fighter1_id
        
        # Determine method
        methods = list(self.FINISH_METHODS.keys())
        weights = list(self.FINISH_METHODS.values())
        method = random.choices(methods, weights=weights, k=1)[0]
        
        # Round ended
        if method in ("KO", "TKO", "SUB"):
            round_ended = random.choices([1, 2, 3], weights=[30, 40, 30], k=1)[0]
        else:
            round_ended = 3

        # FINISH-DETAIL-PERSIST: no specialty vocab on this fallback path
        return winner_id, loser_id, method, round_ended, method
    
    def _simulate_single_fight(
        self, 
        fighter1_id: str, 
        fighter2_id: str, 
        is_title_fight: bool,
        event_name: str,
        event_number: int,
        card_slot: str,
        current_week: int,
    ) -> SimulatedFight:
        """
        Simulate a single fight and update all records.
        
        Returns the SimulatedFight record.
        """
        f1 = self.fighters[fighter1_id]
        f2 = self.fighters[fighter2_id]
        
        # Try full engine first
        # FINISH-DETAIL-PERSIST: 5-tuple now (adds specialty_method)
        winner_id, loser_id, method, round_ended, specialty_method = (
            None, None, "", 0, "")
        if self.use_full_engine:
            winner_id, loser_id, method, round_ended, specialty_method = (
                self.simulate_fight_full_engine(
                    fighter1_id, fighter2_id, is_title_fight))

        # Fall back to simple if needed
        if not winner_id:
            winner_id, loser_id, method, round_ended, specialty_method = (
                self.simulate_fight_simple(fighter1_id, fighter2_id))

        # SIMYEAR-DRAW1 — short-circuit draws before the win/loss / title /
        # popularity / fh writes below. When OFF, the branch is skipped and
        # legacy behaviour (f2 gets the W, f1 gets the L, title can transfer
        # on a drawn title fight) stands.
        if SIMYEAR_DRAW_RECORD_ON and method == 'DRAW':
            global SIMYEAR_DRAW_RECORD_COUNTER
            SIMYEAR_DRAW_RECORD_COUNTER += 1
            f1 = self.fighters[fighter1_id]
            f2 = self.fighters[fighter2_id]
            # The win path uses `weight_class = winner.weight_class` at the title
            # block and in fh entries; on a draw there is no winner, but both
            # fighters are in the same weight class (title fights require it;
            # non-title sim fights are also same-weight). Keep the same
            # expression the win path uses — see R3.
            weight_class = f1.weight_class
            # Records: draws += 1 for both; wins/losses untouched.
            f1.draws = getattr(f1, 'draws', 0) + 1
            f2.draws = getattr(f2, 'draws', 0) + 1
            # Streaks: a draw ends both streaks; set current_win_streak and
            # current_loss_streak to 0 for both fighters.
            f1.current_win_streak = 0
            f1.current_loss_streak = 0
            f2.current_win_streak = 0
            f2.current_loss_streak = 0
            # Title: Van ruling 2026-12-26 16:21 — a drawn title fight is a
            # successful defense: belt kept, defense count +1, belt_history
            # records a defense. Vacant-title draw: belt stays vacant, no
            # defense recorded (there is no current champion to defend).
            if is_title_fight:
                _champ_id = self.title_holders.get(weight_class)
                if _champ_id is not None:
                    # Which participant is the champion?
                    if _champ_id in (fighter1_id, fighter2_id):
                        self.belt_history.record_title_defense(weight_class)
                # vacant-title draw: belt stays vacant (do nothing).
            # Popularity: skipped (no change on a draw, matching the live
            # AI-card draw's non-handling of popularity).
            # Last-fight week: both fighters still fought — record it.
            f1.last_fight_week = current_week
            f2.last_fight_week = current_week
            self.fighter_last_fight[fighter1_id] = current_week
            self.fighter_last_fight[fighter2_id] = current_week
            # SIMYEAR-DRAW1 — booking: both fighters get the rest / next-
            # bookable setting that a fighter gets after a decision when he is
            # not on a losing streak (Van ruling 2026-12-20 "e"). No retirement
            # roll fires (branch returns before _maybe_retire_post_fight).
            try:
                from matchmaking import calculate_cooldown as _calc_cd
                for _ftr in (f1, f2):
                    _cd = _calc_cd(is_champion=bool(getattr(_ftr, 'is_champion', False)),
                                    lose_streak=0,
                                    won_last_fight=False)
                    _lead = 0
                    if self._bridge is not None:
                        _rank = 0 if _ftr.is_champion else self._get_fighter_rank(_ftr.fighter_id, _ftr.weight_class)
                        _lead = self._bridge._weeks_out_for_fight(_rank, None)
                    self._next_bookable[_ftr.fighter_id] = current_week + _cd + _lead
                    self._next_bookable_cd_only[_ftr.fighter_id] = current_week + _cd
            except Exception as _s2_cd_e:
                print(f"⚠️  [SIMYEAR-DRAW1] next-bookable set FAILED on draw for {fighter1_id}/{fighter2_id}: {type(_s2_cd_e).__name__}: {_s2_cd_e}")
            # Rank snapshots for fh entries.
            _f1_rank_now = self._get_fighter_rank(fighter1_id, f1.weight_class)
            _f2_rank_now = self._get_fighter_rank(fighter2_id, f2.weight_class)
            # Rivalry decider as a draw starter.
            if RIVALRY_AVAILABLE:
                try:
                    _is_main_event = (card_slot == 'main_event')
                    _total_rounds = 5 if (is_title_fight or _is_main_event) else 3
                    ctx = FightContext(
                        fight_id=f'sim_{event_name}_{fighter1_id}',
                        fighter1_id=fighter1_id,
                        fighter2_id=fighter2_id,
                        fighter1_name=f1.name,
                        fighter2_name=f2.name,
                        winner_id=None,
                        method='DRAW',
                        is_title_fight=is_title_fight,
                        is_main_event=_is_main_event,
                        round_ended=round_ended or 3,
                        total_rounds=_total_rounds,
                        was_close=False,
                        was_controversial=False,
                    )
                    import rivalry as _r_mod_s1
                    if getattr(_r_mod_s1, 'RIVALRY_EARNED_ON', False):
                        _prior_entries_s1 = [
                            e for e in (getattr(f1, 'fight_history', None) or [])
                            if isinstance(e, dict) and e.get('opponent_id') == fighter2_id
                        ]
                        _r_mod_s1.earned_rivalry_decide(
                            get_rivalry_system(), ctx,
                            pair_fought_before=len(_prior_entries_s1) > 0,
                            belt_changed=False,
                            is_draw=True,
                            decision_type='none',
                            upset_bonus=0,
                            prior_fights=len(_prior_entries_s1),
                            prior_winner_a_count=0,
                            prior_winner_b_count=0,
                            path='pregen',
                        )
                    else:
                        get_rivalry_system().process_fight(ctx)
                    self.rivalry_seeded_count += 1
                except Exception as _s3_riv_e:
                    # Failures are counted and printed, never silent.
                    self.rivalry_failed_count += 1
                    import traceback as _tb_s3
                    print(f"⚠️  [SIMYEAR-DRAW1] rivalry decider raised on draw "
                          f"{fighter1_id}/{fighter2_id} week={current_week}: "
                          f"{type(_s3_riv_e).__name__}: {_s3_riv_e}")
                    _tb_s3.print_exc()
            # fh entries — result='D', method='Draw', decision_type='none'.
            _fh_f1 = {
                'event_name': event_name, 'event_number': event_number,
                'opponent_id': fighter2_id, 'opponent_name': f2.name,
                'result': 'D', 'method': 'Draw',
                'round': round_ended or 3,
                'was_title_fight': is_title_fight,
                'weight_class': weight_class,
                'week': current_week,
                'specialty_method': 'DRAW',
                'opponent_rank_at_fight': _f2_rank_now,
                'decision_type': 'none',
            }
            _fh_f2 = {
                'event_name': event_name, 'event_number': event_number,
                'opponent_id': fighter1_id, 'opponent_name': f1.name,
                'result': 'D', 'method': 'Draw',
                'round': round_ended or 3,
                'was_title_fight': is_title_fight,
                'weight_class': weight_class,
                'week': current_week,
                'specialty_method': 'DRAW',
                'opponent_rank_at_fight': _f1_rank_now,
                'decision_type': 'none',
            }
            f1.fight_history.append(_fh_f1)
            f2.fight_history.append(_fh_f2)
            # Record the SimulatedFight so the caller still has a record
            # object (with no winner / loser name set; method 'DRAW').
            fight = SimulatedFight(
                winner_id=None,
                loser_id=None,
                winner_name='',
                loser_name='',
                method='DRAW',
                round_ended=round_ended or 3,
                was_title_fight=is_title_fight,
                event_name=event_name,
                event_number=event_number,
                card_slot=card_slot,
                weight_class=weight_class,
                specialty_method='DRAW',
                opponent_rank_at_fight=None,
            )
            self.fight_history.append(fight)
            return fight

        winner = self.fighters[winner_id]
        loser = self.fighters[loser_id]
        
        # Update records
        winner.wins += 1
        loser.losses += 1
        
        # Track finish types
        if method in ("KO", "TKO"):
            winner.ko_wins += 1
        elif method == "SUB":
            winner.sub_wins += 1
        
        # Update streaks
        winner.current_win_streak += 1
        winner.current_loss_streak = 0
        loser.current_win_streak = 0
        loser.current_loss_streak += 1

        # Post-fight retirement check (lose-streak ≥3 triggers a roll)
        self._maybe_retire_post_fight(loser, current_week, event_name)

        # Record each fighter's next-bookable week from the live cooldown + lead-time rules.
        try:
            from matchmaking import calculate_cooldown as _calc_cd
            if self._bridge is None and not getattr(self, '_warned_no_bridge', False):
                print(f"⚠️  [RANKINGS-E] sim has no bridge handle; lead-time term will be 0 for the simulated year")
                self._warned_no_bridge = True
            for _ftr, _won in ((winner, True), (loser, False)):
                _cd = _calc_cd(is_champion=bool(getattr(_ftr, 'is_champion', False)),
                                lose_streak=(0 if _won else _ftr.current_loss_streak),
                                won_last_fight=_won)
                _lead = 0
                if self._bridge is not None:
                    _rank = 0 if _ftr.is_champion else self._get_fighter_rank(_ftr.fighter_id, _ftr.weight_class)
                    _lead = self._bridge._weeks_out_for_fight(_rank, None)
                self._next_bookable[_ftr.fighter_id] = current_week + _cd + _lead
                self._next_bookable_cd_only[_ftr.fighter_id] = current_week + _cd
        except Exception as _rankings_e_sim_e:
            print(f"⚠️  [RANKINGS-E] sim-side next-bookable record FAILED for {getattr(winner, 'fighter_id', '?')}/{getattr(loser, 'fighter_id', '?')}: {type(_rankings_e_sim_e).__name__}: {_rankings_e_sim_e}")

        # Handle title
        was_title_defense = False
        _belt_changed_r1 = False  # RIVALRY-EARNED1 snapshot, read in rivalry block below
        if is_title_fight:
            weight_class = winner.weight_class
            old_champion_id = self.title_holders.get(weight_class)

            if old_champion_id == loser.fighter_id:
                # Title changes hands!
                _belt_changed_r1 = True
                loser.is_champion = False
                winner.is_champion = True
                self.title_holders[weight_class] = winner.fighter_id
                
                # Record in belt history
                self.belt_history.title_changes_hands(
                    new_champion_id=winner.fighter_id,
                    new_champion_name=winner.name,
                    old_champion_id=loser.fighter_id,
                    old_champion_name=loser.name,
                    weight_class=weight_class,
                    week=current_week,
                    event_name=event_name,
                    method=method,
                )
            elif old_champion_id == winner.fighter_id:
                # Successful title defense
                was_title_defense = True
                self.belt_history.record_title_defense(weight_class)
            else:
                # Vacant-title fight (no current champion): winner claims the vacated belt.
                # Records into belt_history with a distinguishing won_method.
                winner.is_champion = True
                self.title_holders[weight_class] = winner.fighter_id
                self.belt_history.crown_initial_champion(
                    fighter_id=winner.fighter_id,
                    fighter_name=winner.name,
                    weight_class=weight_class,
                    week=current_week,
                    event_name=event_name,
                    won_method=f"Won Vacant Title ({method})",
                )
        
        # Update popularity
        winner_pop_change = calculate_popularity_change(
            won=True,
            method=method,
            was_title_fight=is_title_fight,
            was_title_defense=was_title_defense,
            win_streak=winner.current_win_streak,
            loss_streak=0,
            current_popularity=winner.popularity,
        )
        loser_pop_change = calculate_popularity_change(
            won=False,
            method=method,
            was_title_fight=is_title_fight,
            was_title_defense=False,
            win_streak=0,
            loss_streak=loser.current_loss_streak,
            current_popularity=loser.popularity,
        )
        
        winner.popularity = max(0, min(100, winner.popularity + winner_pop_change))
        loser.popularity = max(0, min(100, loser.popularity + loser_pop_change))
        
        # Update last fight week
        winner.last_fight_week = current_week
        loser.last_fight_week = current_week
        self.fighter_last_fight[winner_id] = current_week
        self.fighter_last_fight[loser_id] = current_week

        # Sim-seed rivalry: feed every sim fight through the rivalry system
        # so repeat matchups build heat retroactively. Persistence wired in
        # Ship #24; sim-built rivalries survive into player runtime via the
        # bridge save/load path. Per-fight try/except so a rivalry bookkeeping
        # issue can't crash world-gen.
        if RIVALRY_AVAILABLE:
            try:
                _is_main_event = (card_slot == "main_event")
                _total_rounds = 5 if (is_title_fight or _is_main_event) else 3
                ctx = FightContext(
                    fight_id=f"sim_{event_name}_{winner_id}",
                    fighter1_id=winner.fighter_id,
                    fighter2_id=loser.fighter_id,
                    fighter1_name=winner.name,
                    fighter2_name=loser.name,
                    winner_id=winner.fighter_id,
                    method=method,
                    is_title_fight=is_title_fight,
                    is_main_event=_is_main_event,
                    round_ended=round_ended,
                    total_rounds=_total_rounds,
                    was_close=(method == "SPLIT"),
                    was_controversial=False,
                )
                import rivalry as _r_mod
                if getattr(_r_mod, 'RIVALRY_EARNED_ON', False):
                    # R2: shared decider.
                    _prior_entries = [e for e in (getattr(winner, 'fight_history', None) or [])
                                       if isinstance(e, dict) and e.get('opponent_id') == loser.fighter_id]
                    _pair_fought_before = len(_prior_entries) > 0
                    _prior_fights = len(_prior_entries)
                    # Winner-side counts from winner's history (res='W' = this
                    # fighter (winner) won that past fight)
                    _prior_winner_a = sum(1 for e in _prior_entries if e.get('result') == 'W')
                    _prior_winner_b = sum(1 for e in _prior_entries if e.get('result') == 'L')
                    _wr = self._get_fighter_rank(winner.fighter_id, winner.weight_class)
                    _lr = self._get_fighter_rank(loser.fighter_id, loser.weight_class)
                    _lr_i = _lr if _lr is not None and _lr > 0 else None
                    _wr_i = _wr if _wr is not None and _wr > 0 else None
                    _upset_bonus = 0
                    if _lr_i is not None and _lr_i <= 10 and (_wr_i is None or _wr_i >= _lr_i + 5):
                        _upset_bonus = 10
                    _dt = getattr(self, '_last_decision_type', 'none') or 'none'
                    if method not in ('DEC', 'SPLIT'):
                        _dt = 'none'
                    _is_draw_pr = (method == 'DRAW')
                    _r_mod.earned_rivalry_decide(
                        get_rivalry_system(), ctx,
                        pair_fought_before=_pair_fought_before,
                        belt_changed=_belt_changed_r1,
                        is_draw=_is_draw_pr,
                        decision_type=_dt,
                        upset_bonus=_upset_bonus,
                        prior_fights=_prior_fights,
                        prior_winner_a_count=_prior_winner_a,
                        prior_winner_b_count=_prior_winner_b,
                        path='pregen',
                    )
                else:
                    get_rivalry_system().process_fight(ctx)
                self.rivalry_seeded_count += 1
            except Exception:
                self.rivalry_failed_count += 1

        # FINISH-DETAIL-PERSIST: rank-at-fight-time snapshots.
        # Both fighters need their rank captured NOW, before this fight's
        # result feeds into _update_rankings_after_fight elsewhere and shifts
        # positions. From each fighter's history-entry perspective,
        # opponent_rank_at_fight = the OTHER fighter's rank at fight time.
        _winner_rank_now = self._get_fighter_rank(winner_id, winner.weight_class)
        _loser_rank_now  = self._get_fighter_rank(loser_id, loser.weight_class)

        # Create fight record
        fight = SimulatedFight(
            winner_id=winner_id,
            loser_id=loser_id,
            winner_name=winner.name,
            loser_name=loser.name,
            method=method,
            round_ended=round_ended,
            was_title_fight=is_title_fight,
            event_name=event_name,
            event_number=event_number,
            card_slot=card_slot,
            weight_class=winner.weight_class,
            # FINISH-DETAIL-PERSIST
            specialty_method=specialty_method,
            opponent_rank_at_fight=_loser_rank_now,  # canonical: loser's rank
        )

        # Add to fight history
        self.fight_history.append(fight)

        # Add to fighter's personal history
        fight_record_winner = {
            "event_name": event_name,
            "event_number": event_number,
            "opponent_id": loser_id,
            "opponent_name": loser.name,
            "result": "W",
            "method": method,
            "round": round_ended,
            "was_title_fight": is_title_fight,
            "weight_class": winner.weight_class,
            "week": current_week,
            # FINISH-DETAIL-PERSIST — opponent is loser here
            "specialty_method": specialty_method,
            "opponent_rank_at_fight": _loser_rank_now,
        }
        fight_record_loser = {
            "event_name": event_name,
            "event_number": event_number,
            "opponent_id": winner_id,
            "opponent_name": winner.name,
            "result": "L",
            "method": method,
            "round": round_ended,
            "was_title_fight": is_title_fight,
            "weight_class": loser.weight_class,
            "week": current_week,
            # FINISH-DETAIL-PERSIST — opponent is winner here
            "specialty_method": specialty_method,
            "opponent_rank_at_fight": _winner_rank_now,
        }

        # RIVALRY-EARNED1 — decision_type on fh entries, only when switch ON.
        try:
            import rivalry as _r_mod
            if getattr(_r_mod, 'RIVALRY_EARNED_ON', False):
                _dt = getattr(self, '_last_decision_type', 'none') or 'none'
                # only decisions carry a decision_type; other methods get 'none'
                if method not in ('DEC', 'SPLIT'):
                    _dt = 'none'
                fight_record_winner['decision_type'] = _dt
                fight_record_loser['decision_type']  = _dt
        except Exception:
            pass

        winner.fight_history.append(fight_record_winner)
        loser.fight_history.append(fight_record_loser)

        return fight
    
    def _get_fighter_rank(self, fighter_id: str, weight_class: str) -> Optional[int]:
        """Get fighter's current rank in their division"""
        ranked_list = self.division_rankings.get(weight_class, [])
        for fid, rank in ranked_list:
            if fid == fighter_id:
                return rank
        return None
    
    def _is_fighter_available(self, fighter_id: str, current_week: int, booked_this_week: Set[str]) -> bool:
        """Check if fighter is available for booking"""
        fighter = self.fighters.get(fighter_id)
        if fighter is None or not fighter.is_active:
            return False

        if fighter_id in booked_this_week:
            return False

        # Cooldown check (minimum 4 weeks between fights)
        last_fight = self.fighter_last_fight.get(fighter_id, -10)
        if current_week - last_fight < 4:
            return False

        # Honour the live cooldown + lead-time rule set in _simulate_single_fight.
        if self._next_bookable.get(fighter_id, 0) > current_week:
            return False

        return True

    def _recent_opponent_ids(self, fighter: 'GeneratedFighter',
                              n: int = 3) -> Set[str]:
        """Return the most-recent N opponent IDs from fighter's
        history (newest first). Used by _find_opponent to prevent
        immediate rematches during pre-gen — the Davies-vs-Rozenstruik
        9-times pattern came from this loop having no rematch guard."""
        history = getattr(fighter, 'fight_history', []) or []
        recent: List[str] = []
        for h in reversed(history):
            if not isinstance(h, dict):
                continue
            opp = h.get('opponent_id')
            if opp and opp not in recent:
                recent.append(opp)
                if len(recent) >= n:
                    break
        return set(recent)

    def _wins_since_last_meeting(self, contender: 'GeneratedFighter',
                                  champ_id: str) -> int:
        """Count wins vs DIFFERENT opponents since contender's last
        meeting with champ_id. Used to require world-gen title rematches
        to have at least 1 intervening win — softer than the live-game
        2-win rule because pre-gen has less history to work with."""
        history = getattr(contender, 'fight_history', []) or []
        wins = 0
        seen: Set[str] = set()
        for h in reversed(history):
            if not isinstance(h, dict):
                continue
            opp = h.get('opponent_id', '')
            if opp == champ_id:
                break
            if h.get('result') == 'W' and opp and opp not in seen:
                seen.add(opp)
                wins += 1
        return wins
    
    def update_rankings(self):
        """Recalculate rankings based on current records."""
        for weight_class in WEIGHT_CLASSES:
            division_fighters = [
                f for f in self.fighters.values()
                if f.weight_class == weight_class and f.is_active
            ]
            
            # Sort by: champion first, then win percentage, then total wins, then popularity
            def rank_key(f: GeneratedFighter):
                total_fights = f.wins + f.losses
                win_pct = f.wins / total_fights if total_fights > 0 else 0
                return (f.is_champion, win_pct, f.wins, f.popularity, f.skill_rating)
            
            sorted_fighters = sorted(division_fighters, key=rank_key, reverse=True)
            
            # Build ranked list (excluding champion)
            ranked = []
            rank = 0
            for fighter in sorted_fighters:
                if fighter.is_champion:
                    fighter.ranking = 0
                    continue
                rank += 1
                fighter.ranking = rank
                if rank <= 15:
                    ranked.append((fighter.fighter_id, rank))
            
            self.division_rankings[weight_class] = ranked
    
    def _get_opponent_rank_range(self, rank: int) -> Tuple[int, int, float]:
        """Get realistic opponent rank range based on UFC patterns.
        
        Returns: (min_rank, max_rank, unranked_chance)
        """
        if rank <= 0:
            return (11, 15, 0.70)  # Unranked
        elif rank <= 3:
            return (1, 6, 0.05)    # Top 3 fight other top 5
        elif rank <= 5:
            return (2, 8, 0.05)    # #4-5 fight top 8
        elif rank <= 7:
            return (4, 10, 0.10)   # #6-7 fight #4-10
        elif rank <= 10:
            return (5, 13, 0.15)   # #8-10 fight #5-13
        elif rank <= 12:
            return (8, 15, 0.30)   # #11-12 fight #8-15
        else:
            return (10, 15, 0.40)  # #13-15 frequently fight unranked
    
    def _find_opponent(
        self, 
        fighter: GeneratedFighter, 
        available_fighters: List[GeneratedFighter],
        booked_this_week: Set[str],
        current_week: int,
    ) -> Optional[GeneratedFighter]:
        """Find appropriate opponent using UFC-style matchmaking with popularity consideration"""
        
        fighter_rank = self._get_fighter_rank(fighter.fighter_id, fighter.weight_class) or 0
        ranked_list = self.division_rankings.get(fighter.weight_class, [])
        ranked_ids = {fid for fid, _ in ranked_list}
        
        # Champion logic
        if fighter.is_champion:
            # Champions fight top 5 contenders. Rematch guards: skip
            # any contender from fighter's last 3 opponents AND require
            # ≥1 intervening win when this would be a title rematch.
            # If guards reject all candidates, fall back to unfiltered
            # so a champion never sits idle when a thin top 5 forces
            # the issue.
            _fighter_recent = self._recent_opponent_ids(fighter, n=3)
            candidates = []
            for fid, rank in ranked_list[:5]:
                opp = self.fighters.get(fid)
                if opp and self._is_fighter_available(fid, current_week, booked_this_week):
                    if fid in _fighter_recent:
                        # Possible rematch — require at least 1
                        # intervening win for the contender.
                        if self._wins_since_last_meeting(
                                opp, fighter.fighter_id) < 1:
                            continue
                    candidates.append(opp)
            if not candidates:
                # Fallback: ignore rematch guards rather than no fight
                for fid, rank in ranked_list[:5]:
                    opp = self.fighters.get(fid)
                    if opp and self._is_fighter_available(
                            fid, current_week, booked_this_week):
                        candidates.append(opp)
            if candidates:
                # Prefer higher ranked opponents
                return random.choice(candidates[:3]) if len(candidates) >= 3 else random.choice(candidates)
        
        min_rank, max_rank, unranked_chance = self._get_opponent_rank_range(fighter_rank)

        # Rematch guard prep — fighter's last 3 opponents are blocked
        # unless they also have an intervening fight (both-fought-since).
        _fighter_recent = self._recent_opponent_ids(fighter, n=3)

        # Build candidate pools
        ranked_candidates = []
        unranked_candidates = []

        for opp in available_fighters:
            if opp.fighter_id == fighter.fighter_id:
                continue
            if opp.is_champion:
                continue
            if not self._is_fighter_available(opp.fighter_id, current_week, booked_this_week):
                continue
            if opp.camp_id and fighter.camp_id and opp.camp_id == fighter.camp_id:
                continue  # Same camp
            # Rematch guard: skip if both fighters are in each other's
            # recent-3 lists. Single-sided overlap is allowed (covers
            # cases where one fighter has more total fights than the
            # other and the older-pair overlap doesn't reflect actual
            # rematch tension).
            if opp.fighter_id in _fighter_recent:
                _opp_recent = self._recent_opponent_ids(opp, n=3)
                if fighter.fighter_id in _opp_recent:
                    continue

            opp_rank = self._get_fighter_rank(opp.fighter_id, opp.weight_class) or 0
            
            if opp_rank > 0:
                if min_rank <= opp_rank <= max_rank:
                    # Weight by rank proximity and popularity
                    rank_diff = abs(fighter_rank - opp_rank) if fighter_rank > 0 else opp_rank
                    weight = max(1, 10 - rank_diff) + (opp.popularity // 20)
                    ranked_candidates.append((opp, weight))
            else:
                unranked_candidates.append(opp)
        
        # Decide: fight unranked or ranked?
        if fighter_rank == 0 or fighter_rank > 15:
            # Unranked fighter - mostly fight unranked
            if unranked_candidates and random.random() < 0.70:
                # Prefer opponents with similar skill/popularity
                unranked_candidates.sort(key=lambda x: abs(x.skill_rating - fighter.skill_rating))
                return random.choice(unranked_candidates[:5]) if len(unranked_candidates) >= 5 else random.choice(unranked_candidates)
            elif ranked_candidates:
                lower_ranked = [(o, w) for o, w in ranked_candidates if (self._get_fighter_rank(o.fighter_id, o.weight_class) or 99) >= 11]
                if lower_ranked:
                    opps, weights = zip(*lower_ranked)
                    return random.choices(opps, weights=weights)[0]
        else:
            # Ranked fighter
            if random.random() < unranked_chance and unranked_candidates:
                return random.choice(unranked_candidates)
            elif ranked_candidates:
                opps, weights = zip(*ranked_candidates)
                return random.choices(opps, weights=weights)[0]
        
        # Fallback
        if unranked_candidates:
            return random.choice(unranked_candidates)
        if ranked_candidates:
            return ranked_candidates[0][0]
        
        return None
    
    def _build_event_card(self, week: int, booked_fighters: Set[str]) -> SimulatedEvent:
        """
        Build a complete event card for a given week.
        
        UFC-style structure:
        - Main Event (1): Title fight or high star power
        - Co-Main (1): Top ranked bout
        - Main Card (3-4): Ranked fights
        - Prelims (4-5): Mix of ranked/unranked
        - Early Prelims (3-4): Unranked prospects
        """
        event_number = self.next_event_number
        self.next_event_number += 1
        event_name = f"Cage Dynasty {event_number}"
        
        event = SimulatedEvent(
            event_number=event_number,
            event_name=event_name,
            week_number=week,
        )
        
        fights_this_card: List[SimulatedFight] = []
        booked_this_card: Set[str] = set()
        
        def book_fighter(fid: str):
            booked_this_card.add(fid)
            booked_fighters.add(fid)
        
        def all_booked() -> Set[str]:
            return booked_fighters | booked_this_card
        
        def is_available(fid: str) -> bool:
            return self._is_fighter_available(fid, week, all_booked())
        
        def get_available_in_division(wc: str) -> List[GeneratedFighter]:
            """Get all available fighters in a weight class"""
            return [
                f for f in self.fighters.values()
                if f.weight_class == wc and is_available(f.fighter_id)
            ]
        
        def make_fight(f1_id: str, f2_id: str, is_title: bool, card_slot: str) -> Optional[SimulatedFight]:
            """Helper to create a fight with correct signature"""
            if not is_available(f1_id) or not is_available(f2_id):
                return None
            if f1_id == f2_id:
                return None
            try:
                fight = self._simulate_single_fight(
                    fighter1_id=f1_id,
                    fighter2_id=f2_id,
                    is_title_fight=is_title,
                    event_name=event_name,
                    event_number=event_number,
                    card_slot=card_slot,
                    current_week=week,
                )
                return fight
            except Exception:
                return None
        
        def find_opponent_for(fighter: GeneratedFighter) -> Optional[GeneratedFighter]:
            """Find opponent using the correct signature"""
            available = get_available_in_division(fighter.weight_class)
            return self._find_opponent(fighter, available, all_booked(), week)
        
        # Shuffle weight classes for variety
        divisions = list(WEIGHT_CLASSES)
        random.shuffle(divisions)
        
        # === MAIN EVENT ===
        main_event_fight = None

        # First priority: Vacant-title fight (champion retired or otherwise vacated)
        for wc in list(self.vacant_divisions):
            if main_event_fight:
                break
            rankings = self.division_rankings.get(wc, [])
            top_contenders = [fid for fid, _ in rankings[:5] if is_available(fid)]
            if len(top_contenders) >= 2:
                f1_id, f2_id = top_contenders[0], top_contenders[1]
                fight = make_fight(f1_id, f2_id, True, "main_event")
                if fight:
                    main_event_fight = fight
                    book_fighter(f1_id)
                    book_fighter(f2_id)
                    # Vacant belt is now claimed; clear from set
                    self.vacant_divisions.discard(wc)

        # Second try: Title fight
        for wc in divisions:
            if main_event_fight:
                break
            champion_id = self.title_holders.get(wc)
            if not champion_id or not is_available(champion_id):
                continue
            # Find top contender
            rankings = self.division_rankings.get(wc, [])
            for contender_id, _ in rankings[:5]:
                if contender_id != champion_id and is_available(contender_id):
                    fight = make_fight(champion_id, contender_id, True, "main_event")
                    if fight:
                        main_event_fight = fight
                        book_fighter(champion_id)
                        book_fighter(contender_id)
                        break
        
        # Second try: Top ranked matchup
        if not main_event_fight:
            for wc in divisions:
                if main_event_fight:
                    break
                rankings = self.division_rankings.get(wc, [])
                for i, (f1_id, _) in enumerate(rankings[:3]):
                    if main_event_fight:
                        break
                    if not is_available(f1_id):
                        continue
                    for f2_id, _ in rankings[i+1:6]:
                        if is_available(f2_id):
                            fight = make_fight(f1_id, f2_id, False, "main_event")
                            if fight:
                                main_event_fight = fight
                                book_fighter(f1_id)
                                book_fighter(f2_id)
                                break
        
        if main_event_fight:
            event.main_event = main_event_fight
            fights_this_card.append(main_event_fight)
        
        # === CO-MAIN ===
        co_main_fight = None
        for wc in divisions:
            if co_main_fight:
                break
            rankings = self.division_rankings.get(wc, [])
            for f1_id, _ in rankings[:8]:
                if co_main_fight:
                    break
                if not is_available(f1_id):
                    continue
                f1 = self.fighters.get(f1_id)
                if not f1:
                    continue
                opponent = find_opponent_for(f1)
                if opponent and is_available(opponent.fighter_id):
                    fight = make_fight(f1_id, opponent.fighter_id, False, "co_main")
                    if fight:
                        co_main_fight = fight
                        book_fighter(f1_id)
                        book_fighter(opponent.fighter_id)
        
        if co_main_fight:
            event.co_main = co_main_fight
            fights_this_card.append(co_main_fight)
        
        # === MAIN CARD (3-4 fights) ===
        main_card_target = random.randint(3, 4)
        for wc in divisions:
            if len(event.main_card) >= main_card_target:
                break
            rankings = self.division_rankings.get(wc, [])
            for f1_id, _ in rankings[5:15]:
                if len(event.main_card) >= main_card_target:
                    break
                if not is_available(f1_id):
                    continue
                f1 = self.fighters.get(f1_id)
                if not f1:
                    continue
                opponent = find_opponent_for(f1)
                if opponent and is_available(opponent.fighter_id):
                    fight = make_fight(f1_id, opponent.fighter_id, False, "main_card")
                    if fight:
                        event.main_card.append(fight)
                        fights_this_card.append(fight)
                        book_fighter(f1_id)
                        book_fighter(opponent.fighter_id)
        
        # === PRELIMS (4-5 fights) ===
        prelims_target = random.randint(4, 5)
        for wc in divisions:
            if len(event.prelims) >= prelims_target:
                break
            candidates = get_available_in_division(wc)
            random.shuffle(candidates)
            for f1 in candidates[:10]:
                if len(event.prelims) >= prelims_target:
                    break
                if not is_available(f1.fighter_id):
                    continue
                # CHAMP-NO-NONTITLE1: reigning champion must not be
                # booked into this non-title prelim.
                if SIM_CHAMP_NO_NONTITLE and getattr(f1, 'is_champion', False):
                    self._champ_nontitle_blocked += 1
                    continue
                opponent = find_opponent_for(f1)
                if opponent and is_available(opponent.fighter_id):
                    fight = make_fight(f1.fighter_id, opponent.fighter_id, False, "prelims")
                    if fight:
                        event.prelims.append(fight)
                        fights_this_card.append(fight)
                        book_fighter(f1.fighter_id)
                        book_fighter(opponent.fighter_id)
        
        # === EARLY PRELIMS (3-4 fights) ===
        early_target = random.randint(3, 4)
        for wc in divisions:
            if len(event.early_prelims) >= early_target:
                break
            # Prefer unranked
            unranked = [
                f for f in self.fighters.values()
                if f.weight_class == wc 
                and is_available(f.fighter_id)
                and self._get_fighter_rank(f.fighter_id, wc) is None
            ]
            random.shuffle(unranked)
            for f1 in unranked[:8]:
                if len(event.early_prelims) >= early_target:
                    break
                if not is_available(f1.fighter_id):
                    continue
                # CHAMP-NO-NONTITLE1: reigning champion must not be
                # booked into this non-title early prelim.
                if SIM_CHAMP_NO_NONTITLE and getattr(f1, 'is_champion', False):
                    self._champ_nontitle_blocked += 1
                    continue
                opponent = find_opponent_for(f1)
                if opponent and is_available(opponent.fighter_id):
                    fight = make_fight(f1.fighter_id, opponent.fighter_id, False, "early_prelims")
                    if fight:
                        event.early_prelims.append(fight)
                        fights_this_card.append(fight)
                        book_fighter(f1.fighter_id)
                        book_fighter(opponent.fighter_id)
        
        # Add all fights to history
        self.fight_history.extend(fights_this_card)
        
        return event
    
    def simulate_history(self, weeks: int = 120):
        """
        Simulate several years of fight history with real events.
        
        Creates DFC 1 through DFC ~105 (about 1 event per week).
        
        Args:
            weeks: Number of weeks to simulate (120 = ~2.3 years)
        """
        print(f"  Simulating {weeks} weeks of history with real events...")
        
        # Crown initial champions before starting
        self.crown_initial_champions()
        print(f"    Crowned {len(self.title_holders)} inaugural champions")
        
        # Initialize rankings
        self.update_rankings()
        
        # Track fighters who fought recently (for cooldown)
        booked_this_period: Set[str] = set()
        
        for week in range(1, weeks + 1):
            # Annual aging tick (every 52 weeks): age all active fighters,
            # apply attribute decline, roll annual retirement, spawn replacements.
            if week % 52 == 0:
                self._process_annual_aging(year=week // 52, current_week=week)
                # PREGEN-YEARLY-AWARDS1: emit yearly awards for the year that
                # just ended, using the same shared compute_yearly_awards as
                # live-play advance_week. Aging runs first so the year's
                # retirees still appear as candidates for their final year.
                self._compute_yearly_awards_for_year(week=week)

            # Update rankings periodically (every 4 weeks)
            if week % 4 == 0:
                self.update_rankings()

            # Clear period cooldowns periodically
            if week % 2 == 0:
                booked_this_period.clear()

            # Build event card for this week
            event = self._build_event_card(week, booked_this_period)
            self.events.append(event)

            # Progress indicator
            if week % 20 == 0:
                title_fights = sum(1 for e in self.events if e.main_event and e.main_event.was_title_fight)
                print(f"    Week {week}/{weeks} - Cage Dynasty {event.event_number} ({event.total_fights} fights, {title_fights} title fights so far)")

        # Final ranking update
        self.update_rankings()

        # Summary
        title_fights = sum(1 for f in self.fight_history if f.was_title_fight)
        title_changes = sum(
            len([r for r in reigns if r.won_from is not None])
            for reigns in self.belt_history.reigns.values()
        )
        print(f"  Created {len(self.events)} events (Cage Dynasty 1 - {self.next_event_number - 1})")
        print(f"  Total fights: {len(self.fight_history)} | Title fights: {title_fights} | Title changes: {title_changes}")
        print(f"  Aging: {self.retirement_count} retirements ({self.champion_retirement_count} champions) | {self.replacement_count} replacement prospects")
        print(f"  Rivalries seeded: {self.rivalry_seeded_count}" +
              (f" ({self.rivalry_failed_count} failed)" if self.rivalry_failed_count else ""))
    
    def _compute_yearly_awards_for_year(self, week: int) -> None:
        """PREGEN-YEARLY-AWARDS1: emit yearly awards at the annual boundary.

        Adapts per-fighter fight_history → normalized YearlyAwardsFight,
        delegates to the shared compute_yearly_awards helper (same function
        live-play advance_week uses). Skips KO/Sub of Year naturally since
        pre-gen fights adapt with is_fotn=False.
        """
        from awards import compute_yearly_awards, _adapt_pregen_history
        year = week // 52
        year_start = week - 52
        year_fights, all_year_fights = _adapt_pregen_history(
            self.fighters, year_start, week
        )
        if not year_fights:
            return

        # AWARDS-KOTY-SOTY-RESELECT: pre-gen has real rank data — division_rankings
        # is updated every 4 weeks during sim (:2107-2108) and title_holders is
        # the current-week snapshot. Use them so pre-gen KOTY/SOTY score by
        # opponent quality, not just round+method+title.
        def _lookup_rank(fid: str):
            for wc, champ_id in self.title_holders.items():
                if champ_id == fid:
                    return 0
            for wc, ranked_list in self.division_rankings.items():
                for i, (fid_r, _) in enumerate(ranked_list):
                    if fid_r == fid:
                        return i + 1
            return None

        awards, structured = compute_yearly_awards(
            fighters=self.fighters,
            year_fights=year_fights,
            all_year_fights=all_year_fights,
            year=year,
            camps=self.camps,
            resolve_opponent_rank=_lookup_rank,
        )
        self.yearly_awards.append({"year": year, "week": week,
                                   "awards": awards, "structured": structured})
        for award_text in awards:
            print(f"  🏆 [PRE-GEN AWARDS Year {year}] {award_text}")

    # ========================================================================
    # AGING-DURING-SIM
    # ========================================================================

    def _process_annual_aging(self, year: int, current_week: int) -> None:
        """
        Annual tick: age every active fighter by 1 year, apply attribute
        decline, roll annual retirement probability. After retirements,
        spawn replacement prospects 1:1 same-division (Lock 3).
        """
        if not self.aging_system:
            return

        retired_by_division: Dict[str, int] = {}

        for fighter in list(self.fighters.values()):
            if not fighter.is_active:
                continue

            # Age the fighter
            fighter.age += 1

            # Apply attribute decline (returns dict of negative deltas)
            ko_losses = sum(
                1 for fr in fighter.fight_history
                if fr.get("result") == "L" and fr.get("method") in ("KO", "TKO")
            )
            try:
                changes = self.aging_system.apply_annual_decline(
                    fighter_id=fighter.fighter_id,
                    age=fighter.age,
                    current_attributes=fighter.attributes,
                    ko_losses=ko_losses,
                )
            except Exception as e:
                print(f"  [AGING] apply_annual_decline failed for {fighter.name} age {fighter.age}: {e}")
                changes = {}
            for attr, delta in changes.items():
                if attr in fighter.attributes:
                    fighter.attributes[attr] = max(1, fighter.attributes[attr] + delta)
            # Recompute skill_rating from updated attributes
            if fighter.attributes:
                fighter.skill_rating = sum(fighter.attributes.values()) // len(fighter.attributes)

            # Annual retirement roll
            prob = calculate_retirement_probability(
                age=fighter.age,
                current_lose_streak=fighter.current_loss_streak,
                is_champion=fighter.is_champion,
                total_fights=fighter.wins + fighter.losses + fighter.draws,
                morale=50,
            )

            if prob > 0 and random.random() < prob:
                self._retire_fighter(fighter, current_week, reason="Annual age check")
                retired_by_division[fighter.weight_class] = retired_by_division.get(fighter.weight_class, 0) + 1

        # Spawn replacement prospects 1:1 same-division (Lock 3)
        for wc, count in retired_by_division.items():
            for _ in range(count):
                self._spawn_replacement_prospect(wc)

        # Refresh rankings after aging tick (retired fighters drop out)
        self.update_rankings()

    def _maybe_retire_post_fight(self, loser: GeneratedFighter, current_week: int, event_name: str) -> None:
        """Post-fight retirement check: only fires when lose-streak ≥3 (Lock 1)."""
        if not self.aging_system:
            return
        if loser.current_loss_streak < 3:
            return
        if not loser.is_active:
            return

        prob = calculate_retirement_probability(
            age=loser.age,
            current_lose_streak=loser.current_loss_streak,
            is_champion=loser.is_champion,
            total_fights=loser.wins + loser.losses + loser.draws,
            morale=50,
        )

        if prob > 0 and random.random() < prob:
            self._retire_fighter(loser, current_week, reason=f"Post-fight ({event_name})")
            # Spawn 1:1 replacement immediately
            self._spawn_replacement_prospect(loser.weight_class)

    def _retire_fighter(self, fighter: GeneratedFighter, current_week: int, reason: str) -> None:
        """Mark a fighter retired. If champion, vacate the belt and queue a vacant-title fight."""
        fighter.is_active = False
        fighter.retirement_age = fighter.age
        fighter.retirement_week = current_week
        self.retirement_count += 1

        if fighter.is_champion:
            self.champion_retirement_count += 1
            wc = fighter.weight_class
            fighter.is_champion = False
            self.title_holders.pop(wc, None)
            # Belt vacates; next event card prioritizes top-2 vacant-title fight.
            self.belt_history.vacate_belt(
                weight_class=wc,
                week=current_week,
                event_name=reason,
                reason="Retired",
            )
            self.vacant_divisions.add(wc)

    def _spawn_replacement_prospect(self, weight_class: str) -> None:
        """Spawn a developing prospect into the same division and place into a camp if possible."""
        if not self.fighter_gen:
            return
        try:
            prospect = self.fighter_gen.generate_fighter(
                weight_class=weight_class,
                skill_tier="developing",
                age_range=(_cb.REP_PROSPECT_AGE_LO, _cb.REP_PROSPECT_AGE_HI),
                role="NON_K",
                generational=False,
                creating_path="replacement_prospect",
            )
        except Exception:
            return

        self.fighters[prospect.fighter_id] = prospect
        self._place_prospect_in_camp(prospect)
        self.replacement_count += 1

    def _place_prospect_in_camp(self, prospect: GeneratedFighter) -> None:
        """
        Lock 4: walk same-division camps with ≥1 fighter in the prospect's
        weight class, filter to those under MAX_PER_DIVISION, pick the
        lowest-count camp. Fall back to camp_id=None (free agent) if all saturated.
        """
        if not self.camps:
            return  # No camp registry available; remains free agent

        MAX_PER_DIVISION = _cb.PROSPECT_MAX_PER_DIVISION_PER_CAMP
        wc = prospect.weight_class

        # Compute per-camp count of fighters in this division (active only)
        camp_div_counts: Dict[str, int] = {}
        for f in self.fighters.values():
            if f.is_active and f.camp_id and f.weight_class == wc:
                camp_div_counts[f.camp_id] = camp_div_counts.get(f.camp_id, 0) + 1

        # Qualifying = camps that already have ≥1 in this division and are under cap
        qualifying = [
            (cid, count) for cid, count in camp_div_counts.items()
            if count < MAX_PER_DIVISION and cid in self.camps
        ]
        if not qualifying:
            return  # Saturated; remains free agent

        qualifying.sort(key=lambda pair: pair[1])  # Lowest-count first
        chosen_cid = qualifying[0][0]
        prospect.camp_id = chosen_cid
        camp = self.camps.get(chosen_cid)
        if camp is not None:
            camp.fighter_ids.append(prospect.fighter_id)

    def calculate_rankings(self) -> Dict[str, List[str]]:
        """Calculate and return final rankings"""
        self.update_rankings()
        
        rankings: Dict[str, List[str]] = {}
        for wc in WEIGHT_CLASSES:
            ranked_list = self.division_rankings.get(wc, [])
            rankings[wc] = [fid for fid, _ in ranked_list[:15]]
        
        return rankings
    
    def get_next_event_number(self) -> int:
        """Return the next event number for the player's game"""
        return self.next_event_number


# ============================================================================
# WORLD INITIALIZER (Main Class)
# ============================================================================

class WorldInitializer:
    """
    Initializes the game world with fighters, camps, and history.
    
    This is the main entry point for world generation.
    """
    
    def __init__(self, game_state, starting_year: int = 2025, history_weeks: int = 120, bridge=None):
        """
        Initialize the world initializer.

        Args:
            game_state: The GameState object to populate
            starting_year: Year the game starts
            history_weeks: Weeks of history to simulate (120 = ~2.3 years)
            bridge: Optional GameBridge handle (for surfacing sim-time
                state like AI camp equipment back to the bridge).
        """
        self.game_state = game_state
        self._bridge = bridge
        self.starting_year = starting_year
        self.history_weeks = history_weeks
        
        self.fighter_gen = FighterGenerator(starting_year)
        self.camp_gen = CampGenerator()
        
        self.fighters: Dict[str, GeneratedFighter] = {}
        self.camps: Dict[str, GeneratedCamp] = {}
        
        # Store history simulator for event number
        self._history_sim: Optional[HistorySimulator] = None
    
    def generate_fighters(self) -> None:
        """Generate all fighters for the promotion.

        WORLDGEN-LADDER1 F1/F2/F6 — per division pre-plan K roles
        (K_EST / K_RIS) before any fighter is generated, then run a
        sport-wide G lottery to mark generational fighters (≤3 per
        division). Non-K fighters get role NON_K.
        """

        print("Generating fighters...")

        # Division plan: wc -> (num_fighters, roles[i])
        div_counts: Dict[str, int] = {}
        plan: Dict[str, List[str]] = {}
        all_k_slots: List[Tuple[str, int]] = []
        for weight_class in WEIGHT_CLASSES:
            min_fighters, max_fighters = FIGHTERS_PER_DIVISION[weight_class]
            num_fighters = random.randint(min_fighters, max_fighters)
            div_counts[weight_class] = num_fighters
            # F1: pick K ∈ {1..5}
            K = draw_k()
            K = min(K, num_fighters)
            # F2: pick K distinct slots; ceil(K/2) ESTABLISHED
            k_slots = random.sample(range(num_fighters), K)
            n_est = min(K, math.ceil(K / _cb.K_EST_HALF_DENOM))
            est_idx = set(random.sample(k_slots, n_est))
            roles: List[str] = ["NON_K"] * num_fighters
            for idx in k_slots:
                roles[idx] = "K_EST" if idx in est_idx else "K_RIS"
                all_k_slots.append((weight_class, idx))
            plan[weight_class] = roles

        # F6 — sport-wide G ∈ {1..6}, cap 3 per division.
        generational_mask: Set[Tuple[str, int]] = set()
        if all_k_slots:
            G = draw_g()
            G = min(G, len(all_k_slots))
            shuffled = list(all_k_slots)
            random.shuffle(shuffled)
            per_div_count: Dict[str, int] = {}
            picked = 0
            for wc, idx in shuffled:
                if picked >= G:
                    break
                if per_div_count.get(wc, 0) >= _cb.GENERATIONAL_CAP_PER_DIVISION:
                    continue
                generational_mask.add((wc, idx))
                per_div_count[wc] = per_div_count.get(wc, 0) + 1
                picked += 1

        for weight_class in WEIGHT_CLASSES:
            num_fighters = div_counts[weight_class]
            roles = plan[weight_class]

            for i in range(num_fighters):
                role = roles[i]
                # No slot-driven tier or age range. Ordinary (NON_K)
                # world-creation fighters draw an age from the normal
                # distribution anchored on NON_K_AGE_MEAN plus a
                # division shift. Established / rising keep their
                # role-specific bands inside generate_fighter.
                _age_for_call = _draw_non_k_age_normal(weight_class) if role == "NON_K" else None

                fighter = self.fighter_gen.generate_fighter(
                    weight_class=weight_class,
                    role=role,
                    age=_age_for_call,
                    generational=(weight_class, i) in generational_mask,
                    creating_path="world_init",
                )

                # Body frame — gaussian-distributed size relative to class
                # (1=very small, 10=very large). Drives cut severity and
                # division-move signals.
                _bf = int(random.gauss(_cb.BODY_FRAME_MEAN, _cb.BODY_FRAME_STDEV))
                _bf = max(_cb.BODY_FRAME_CLAMP_LO, min(_cb.BODY_FRAME_CLAMP_HI, _bf))
                fighter.body_frame = _bf

                # Natural weight class: where the fighter belongs without
                # cutting. Frames 1-3: could drop a class. 4-7: native.
                # 8-10: could move up.
                _idx = WEIGHT_CLASSES.index(fighter.weight_class) \
                    if fighter.weight_class in WEIGHT_CLASSES else _cb.NAT_WC_MIDDLE_IDX_DEFAULT
                if _bf >= _cb.NAT_WC_MOVE_UP_BODYFRAME and _idx < len(WEIGHT_CLASSES) - 1:
                    fighter.natural_weight_class = WEIGHT_CLASSES[_idx + 1]
                elif _bf <= _cb.NAT_WC_MOVE_DOWN_BODYFRAME and _idx > 0:
                    fighter.natural_weight_class = WEIGHT_CLASSES[_idx - 1]
                else:
                    fighter.natural_weight_class = fighter.weight_class

                # Personality — drives challenge acceptance and offer
                # frequency. Distribution: Competitor 35%, Calculated 20%,
                # Hungry 20%, Warrior 15%, Political 10%.
                _personalities = ["Competitor"] * _cb.PERSONALITY_WEIGHT_COMPETITOR + \
                                 ["Calculated"] * _cb.PERSONALITY_WEIGHT_CALCULATED + \
                                 ["Hungry"] * _cb.PERSONALITY_WEIGHT_HUNGRY + \
                                 ["Warrior"] * _cb.PERSONALITY_WEIGHT_WARRIOR + \
                                 ["Political"] * _cb.PERSONALITY_WEIGHT_POLITICAL
                fighter.personality = random.choice(_personalities)

                self.fighters[fighter.fighter_id] = fighter
        
        print(f"Generated {len(self.fighters)} fighters")
    
    def generate_camps(self, num_camps: int = 40) -> None:
        """Generate AI training camps with realistic distribution"""
        
        print("Generating camps...")
        
        # More camps, better distribution
        # Target: ~40 camps for ~280 fighters = avg 7 fighters/camp
        tier_counts = {
            "ELITE": 3,      # 3 super-gyms (10-15 fighters each)
            "NATIONAL": 6,   # 6 national gyms (6-10 fighters each)
            "REGIONAL": 10,  # 10 regional gyms (4-7 fighters each)
            "LOCAL": 14,     # 14 local gyms (2-5 fighters each)
            "GARAGE": 7,     # 7 garage gyms (1-3 fighters each)
        }
        
        for tier, count in tier_counts.items():
            for _ in range(count):
                camp = self.camp_gen.generate_camp(tier=tier)
                self.camps[camp.camp_id] = camp
        
        print(f"Generated {len(self.camps)} camps")
    
    def assign_fighters_to_camps(self) -> None:
        """
        Distribute fighters among camps with smart division balancing.
        
        Goals:
        - Each camp gets fighters across multiple divisions (realistic gym)
        - Max 2 fighters per division per camp (allows teammate scenarios)
        - Higher tier camps get higher rated fighters
        - Avoids clustering (e.g., 5 Lightweights in one camp)
        """
        
        print("Assigning fighters to camps...")
        
        # Convert to lists for easier manipulation
        fighters_list = list(self.fighters.values())
        camps_list = list(self.camps.values())
        
        # Sort fighters by skill rating (best first - they go to better camps)
        fighters_list.sort(key=lambda f: f.skill_rating, reverse=True)
        
        # Sort camps by tier (better camps first)
        tier_order = {"ELITE": 0, "NATIONAL": 1, "REGIONAL": 2, "LOCAL": 3, "GARAGE": 4}
        camps_list.sort(key=lambda c: (tier_order[c.tier], -c.reputation))
        
        camp_stats = CampGenerator.TIER_STATS
        
        # Track division counts per camp: {camp_id: {weight_class: count}}
        camp_division_counts: Dict[str, Dict[str, int]] = {
            c.camp_id: {} for c in camps_list
        }
        
        # Max fighters per division per camp
        MAX_PER_DIVISION = 2
        
        def get_division_count(camp_id: str, weight_class: str) -> int:
            return camp_division_counts[camp_id].get(weight_class, 0)
        
        def add_fighter_to_camp(fighter: GeneratedFighter, camp: GeneratedCamp) -> None:
            fighter.camp_id = camp.camp_id
            camp.fighter_ids.append(fighter.fighter_id)
            wc = fighter.weight_class
            camp_division_counts[camp.camp_id][wc] = get_division_count(camp.camp_id, wc) + 1
        
        def can_accept_fighter(camp: GeneratedCamp, fighter: GeneratedFighter) -> bool:
            """Check if camp can accept this fighter (capacity + division limit)"""
            max_fighters = camp_stats[camp.tier]["fighters"][1]
            if len(camp.fighter_ids) >= max_fighters:
                return False
            # Check division limit
            if get_division_count(camp.camp_id, fighter.weight_class) >= MAX_PER_DIVISION:
                return False
            return True
        
        def find_best_camp(fighter: GeneratedFighter, prefer_empty_division: bool = True) -> Optional[GeneratedCamp]:
            """Find best camp for a fighter, preferring camps without someone in their division"""
            available = [c for c in camps_list if can_accept_fighter(c, fighter)]
            
            if not available:
                return None
            
            if prefer_empty_division:
                # Prefer camps with 0 fighters in this division
                empty_div_camps = [
                    c for c in available 
                    if get_division_count(c.camp_id, fighter.weight_class) == 0
                ]
                if empty_div_camps:
                    # Among empty-division camps, prefer higher tier
                    return empty_div_camps[0]
                
                # Next prefer camps with only 1 fighter in division
                one_fighter_camps = [
                    c for c in available
                    if get_division_count(c.camp_id, fighter.weight_class) == 1
                ]
                if one_fighter_camps:
                    return one_fighter_camps[0]
            
            # Fallback: any available camp (prefer higher tier)
            return available[0]
        
        # Assign all fighters with smart distribution
        assigned = 0
        for fighter in fighters_list:
            camp = find_best_camp(fighter, prefer_empty_division=True)
            
            if camp:
                add_fighter_to_camp(fighter, camp)
                assigned += 1
            else:
                # All camps at capacity - force assign to least full camp
                camps_by_space = sorted(
                    camps_list,
                    key=lambda c: len(c.fighter_ids)
                )
                if camps_by_space:
                    add_fighter_to_camp(fighter, camps_by_space[0])
                    assigned += 1
        
        # Ensure minimum fighters per camp (redistribute if needed)
        for camp in camps_list:
            min_fighters = camp_stats[camp.tier]["fighters"][0]
            while len(camp.fighter_ids) < min_fighters:
                # Find a camp with excess fighters to steal from
                donor_camp = None
                for other in camps_list:
                    if other.camp_id == camp.camp_id:
                        continue
                    other_min = camp_stats[other.tier]["fighters"][0]
                    if len(other.fighter_ids) > other_min + 1:
                        donor_camp = other
                        break
                
                if not donor_camp:
                    break  # Can't redistribute more
                
                # Move last fighter from donor to this camp
                fighter_id = donor_camp.fighter_ids.pop()
                fighter = self.fighters.get(fighter_id)
                if fighter:
                    # Update tracking
                    wc = fighter.weight_class
                    camp_division_counts[donor_camp.camp_id][wc] -= 1
                    add_fighter_to_camp(fighter, camp)
        
        # Report distribution stats
        division_clusters = 0
        for camp in camps_list:
            for wc, count in camp_division_counts[camp.camp_id].items():
                if count > 2:
                    division_clusters += 1
        
        if division_clusters == 0:
            print(f"  Smart distribution: No division clusters (max 2 per division per camp)")
    
    def generate_coaches(self) -> None:
        """Generate coaches for all camps based on tier."""
        
        if not COACHES_AVAILABLE or not CoachSystem:
            print("Coach system not available, skipping coach generation.")
            return
        
        print("Generating coaches...")
        
        # Coach count by tier
        COACH_CONFIG = {
            "ELITE": {"count": 5, "head_min": 75, "head_max": 95, "assist_min": 60, "assist_max": 85},
            "NATIONAL": {"count": 4, "head_min": 65, "head_max": 85, "assist_min": 50, "assist_max": 75},
            "REGIONAL": {"count": 3, "head_min": 55, "head_max": 75, "assist_min": 40, "assist_max": 65},
            "LOCAL": {"count": 2, "head_min": 40, "head_max": 65, "assist_min": 30, "assist_max": 55},
            "GARAGE": {"count": 1, "head_min": 25, "head_max": 55, "assist_min": 20, "assist_max": 45},
        }
        
        self._coach_system = CoachSystem()
        total_coaches = 0

        # Ship Coach-3: lazy import COACH_TYPES from game_bridge for
        # dominant coach_type assignment. game_bridge imports world_init,
        # so module-level import would be circular. None if unavailable.
        try:
            from game_bridge import COACH_TYPES as _CT
        except ImportError:
            _CT = None

        def _dominant_coach_type(camp_obj) -> str:
            """Pick the coach_type whose style_match list best covers
            this camp's fighters. Ties broken by COACH_TYPES order."""
            if not _CT or not camp_obj.fighter_ids:
                return "boxing_coach"
            from collections import Counter
            _styles = Counter()
            for _fid in camp_obj.fighter_ids:
                _f = self.fighters.get(_fid)
                # STYLECOHERENCE1 (P5-B2): GeneratedFighter's
                # attribute is .style; pre-fix the getattr fell
                # through and the counter stayed empty (BF-1 site 4).
                _fs = getattr(_f, 'style', None) if _f else None
                if _f and _fs:
                    _styles[_fs] += 1
            if not _styles:
                return "boxing_coach"
            best_type = "boxing_coach"
            best_score = -1
            for _ck, _cd in _CT.items():
                _match_list = _cd.get('style_match', [])
                if not _match_list:
                    continue  # skip universal S&C
                _score = sum(_styles.get(_s, 0) for _s in _match_list)
                if _score > best_score:
                    best_score = _score
                    best_type = _ck
            return best_type

        for camp in self.camps.values():
            config = COACH_CONFIG[camp.tier]
            camp_id = camp.camp_id
            
            nationality_hint = None
            if camp.fighter_ids:
                first_fighter = self.fighters.get(camp.fighter_ids[0])
                if first_fighter:
                    nationality_hint = first_fighter.country
            
            if camp_id not in self._coach_system._camp_coaches:
                self._coach_system._camp_coaches[camp_id] = []
            
            head_coach = generate_coach(
                nationality=nationality_hint if random.random() < 0.7 else None,
                min_overall=config["head_min"],
                max_overall=config["head_max"],
            )
            head_coach.camp_id = camp_id
            head_coach.is_head_coach = True
            self._coach_system._coaches[head_coach.coach_id] = head_coach
            camp.coach_ids.append(head_coach.coach_id)
            self._coach_system._camp_coaches[camp_id].append(head_coach.coach_id)
            total_coaches += 1
            
            for i in range(config["count"] - 1):
                assistant = generate_coach(
                    nationality=nationality_hint if random.random() < 0.5 else None,
                    min_overall=config["assist_min"],
                    max_overall=config["assist_max"],
                )
                assistant.camp_id = camp_id
                assistant.is_head_coach = False
                self._coach_system._coaches[assistant.coach_id] = assistant
                camp.coach_ids.append(assistant.coach_id)
                self._coach_system._camp_coaches[camp_id].append(assistant.coach_id)
                total_coaches += 1

            # Ship Coach-3: assign dominant coach_type from fighter styles
            camp.dominant_coach_type = _dominant_coach_type(camp)

        print(f"Generated {total_coaches} coaches for {len(self.camps)} camps")
    
    def get_coach_system(self):
        """Return the coach system for use by CLI."""
        return getattr(self, '_coach_system', None)

    def simulate_history(self) -> None:
        """Simulate years of fight history with real events"""
        
        print(f"Simulating {self.history_weeks} weeks of fight history...")
        
        self._history_sim = HistorySimulator(
            self.fighters,
            camps=self.camps,
            fighter_gen=self.fighter_gen,
        )
        # Give the sim the bridge handle so it can call the live lead-time rule.
        self._history_sim._bridge = self._bridge
        self._history_sim.simulate_history(self.history_weeks)
        
        # Get final rankings
        rankings = self._history_sim.calculate_rankings()
        
        # Store rankings for later use
        self._rankings = rankings
        self._title_holders = self._history_sim.title_holders
        self._events = self._history_sim.events
        self._belt_history = self._history_sim.belt_history
        # PREGEN-YEARLY-AWARDS1: capture yearly awards emitted during sim
        self._yearly_awards = self._history_sim.yearly_awards
        
        print(f"Simulated {len(self._history_sim.fight_history)} fights across {len(self._events)} events")
    
    def get_next_event_number(self) -> int:
        """Return the next event number for player's game (continues from sim)"""
        if self._history_sim:
            return self._history_sim.get_next_event_number()
        return 1
    
    def get_simulated_events(self) -> List[SimulatedEvent]:
        """Return all simulated events for archives"""
        return getattr(self, '_events', [])
    
    def get_belt_history(self) -> Optional[BeltHistory]:
        """Return belt history for archives/tracking"""
        return getattr(self, '_belt_history', None)

    def get_yearly_awards(self) -> List[Dict[str, Any]]:
        """PREGEN-YEARLY-AWARDS1: return yearly awards emitted during history sim"""
        return getattr(self, '_yearly_awards', [])
    
    def populate_game_state(self) -> None:
        """Add all generated content to the game state"""
        
        print("Populating game state...")
        
        # Add camps
        for camp in self.camps.values():
            self._add_camp_to_state(camp)
        
        # Add fighters (with fight history and popularity)
        for fighter in self.fighters.values():
            self._add_fighter_to_state(fighter)
        
        # Update division state
        for weight_class in WEIGHT_CLASSES:
            self._update_division_state(weight_class)
        
        # Store next event number in game state
        if hasattr(self.game_state, 'next_event_number'):
            self.game_state.next_event_number = self.get_next_event_number()
        
        print("World initialization complete!")
    
    def _add_camp_to_state(self, camp: GeneratedCamp) -> None:
        """Add a generated camp to game state"""
        
        if hasattr(self.game_state, 'add_camp'):
            self.game_state.add_camp(
                camp_id=camp.camp_id,
                name=camp.name,
                tier=camp.tier,
                balance=camp.balance,
                reputation=camp.reputation,
                is_player=False,
                location=camp.location,
            )
        elif hasattr(self.game_state, 'camps'):
            from core.game_state import CampRecord
            self.game_state.camps[camp.camp_id] = CampRecord(
                camp_id=camp.camp_id,
                name=camp.name,
                tier=camp.tier,
                balance=camp.balance,
                reputation=camp.reputation,
                is_player=False,
                fighter_count=len(camp.fighter_ids),
                location=camp.location,
            )
        # Ship AI-Coach: ferry dominant_coach_type onto the registry
        # record so the AI training loop can apply style-fit bonus.
        # Setattr-after-construction is defensive — works for both
        # add_camp and direct-CampRecord paths regardless of whether
        # the underlying class declares the field.
        try:
            _dom = getattr(camp, 'dominant_coach_type', '')
            if _dom and camp.camp_id in self.game_state.camps:
                setattr(self.game_state.camps[camp.camp_id],
                        'dominant_coach_type', _dom)
        except Exception:
            pass

        # Generate equipment for AI camp based on tier
        try:
            import random as _rng_eq
            camp_tier = str(getattr(camp, 'tier', 'GARAGE')).upper()
            _eq_slots = {"GARAGE":2,"LOCAL":4,"REGIONAL":6,"NATIONAL":8,"ELITE":99}
            _eq_types = ["heavy_bags","wrestling_mats","submission_mats",
                         "weight_room","recovery_tank","cage"]
            _allowed_tiers = {
                "GARAGE":   ["BASIC"],
                "LOCAL":    ["BASIC","PRO"],
                "REGIONAL": ["BASIC","PRO","ELITE"],
                "NATIONAL": ["BASIC","PRO","ELITE"],
                "ELITE":    ["BASIC","PRO","ELITE"],
            }
            slots = _eq_slots.get(camp_tier, 2)
            allowed = _allowed_tiers.get(camp_tier, ["BASIC"])
            chosen_types = _rng_eq.sample(_eq_types, min(slots, len(_eq_types)))
            camp_eq = {}
            for et in chosen_types:
                if "ELITE" in allowed and _rng_eq.random() < 0.4:
                    camp_eq[et] = "ELITE"
                elif "PRO" in allowed and _rng_eq.random() < 0.6:
                    camp_eq[et] = "PRO"
                else:
                    camp_eq[et] = "BASIC"
            if hasattr(self, '_bridge') and self._bridge:
                _cid = camp.camp_id
                if not hasattr(self._bridge, '_camp_equipment'):
                    self._bridge._camp_equipment = {}
                self._bridge._camp_equipment[_cid] = camp_eq
        except Exception:
            pass

    def _add_fighter_to_state(self, fighter: GeneratedFighter) -> None:
        """Add a generated fighter to game state with popularity and history"""

        if hasattr(self.game_state, 'add_fighter'):
            self.game_state.add_fighter(
                fighter_id=fighter.fighter_id,
                name=fighter.name,
                weight_class=fighter.weight_class,
                camp_id=fighter.camp_id,
                wins=fighter.wins,
                losses=fighter.losses,
                draws=fighter.draws,
                is_champion=fighter.is_champion,
                popularity=fighter.popularity,
                ko_wins=fighter.ko_wins,
                sub_wins=fighter.sub_wins,
                fight_history=fighter.fight_history,
            )
        elif hasattr(self.game_state, 'fighters'):
            from core.game_state import FighterRecord
            record = FighterRecord(
                fighter_id=fighter.fighter_id,
                name=fighter.name,
                weight_class=fighter.weight_class,
                camp_id=fighter.camp_id,
                wins=fighter.wins,
                losses=fighter.losses,
                draws=fighter.draws,
                ko_wins=fighter.ko_wins,
                sub_wins=fighter.sub_wins,
                is_champion=fighter.is_champion,
                overall_rating=fighter.skill_rating,
                is_active=fighter.is_active,
            )
            # Add popularity if the record supports it
            if hasattr(record, 'popularity'):
                record.popularity = fighter.popularity
            # Add fight history if the record supports it
            if hasattr(record, 'fight_history'):
                record.fight_history = fighter.fight_history.copy() if fighter.fight_history else []
            # Ship K2: body frame + natural weight class for cut mechanics
            if hasattr(record, 'body_frame'):
                record.body_frame = getattr(fighter, 'body_frame', _cb.BODY_FRAME_PERSIST_DEFAULT)
            if hasattr(record, 'natural_weight_class'):
                record.natural_weight_class = getattr(
                    fighter, 'natural_weight_class', fighter.weight_class)
            # Ship K5: persistent personality for challenge/offer mechanics
            if hasattr(record, 'personality'):
                record.personality = getattr(
                    fighter, 'personality', 'Competitor')
            # C25: FighterRecord.fighting_style promoted to a real field.
            # Stamp it here at world-gen so fresh AI fighters carry it
            # into the resolve_gameplan path natively — closes the AI-
            # plans-dead defect that C24 papered over via a fallback.
            # hasattr-guard preserved for old FighterRecord shapes on
            # legacy saves without the field.
            if hasattr(record, 'fighting_style'):
                # STYLECOHERENCE1 (P5-B2): GeneratedFighter's
                # attribute is .style; pre-fix this stamp wrote
                # '' every fresh fighter (BF-1 site 1, C25 mechanism
                # dead-in-write since C25 shipped). Now stamps the
                # world-init-born style so it survives to the bridge
                # backfill (which prefers record.fighting_style over
                # its own seeded random assignment post-P5-B2).
                record.fighting_style = str(getattr(
                    fighter, 'style', '') or '')
            self.game_state.fighters[fighter.fighter_id] = record

        # Ship #32: persist world-gen's actual attribute values into
        # _fighter_data so the bridge's _convert_real_fighter._attr() reads
        # them on demand instead of falling through to the random fallback.
        # Save/load rides the existing dict-key-agnostic serialization at
        # game_state.py:1239 (to_dict) and 1306 (from_dict). Fixes Finding
        # #32 (fighter attributes mutating across Flask reload). Style is
        # populated downstream by game_bridge.py:894-914's enrichment block;
        # don't write it here to avoid duplicate-write churn.
        if hasattr(self.game_state, '_fighter_data') and fighter.attributes:
            _fdata = self.game_state._fighter_data.get(fighter.fighter_id, {})
            # Canonical-name remap: world_init.generate_attributes uses
            # non-canonical keys for 5 stats + 1 dead key. The bridge reads
            # via canonical names and falls back to md5-seeded random if
            # missing, so without this remap world_init's tier-aware
            # distributions for these 5 stats are silently overridden.
            # Pre-ship fix before clinch_control work.
            _canonical_remap = {
                'clinch':    'clinch_striking',
                'wrestling': 'takedowns',
                'bjj':       'guard',
                'iq':        'fight_iq',
                'accuracy':  'striking_defense',
            }
            for _key, _val in fighter.attributes.items():
                # P3-4d: 'power' is now a canonical stat — was dropped
                # pre-C23 as "no canonical analog" but is the D7 lane
                # split target. Passes through here alongside the
                # 5 remap keys unchanged.
                _canonical = _canonical_remap.get(_key, _key)
                _fdata[_canonical] = int(_val)
            # Power was rolled at generate_attributes-time (post-template,
            # pre-persist); the canonical-remap loop above already copied it
            # into _fdata. Nothing re-writes it here — the D18 model, the
            # style clinch bonus, and the style takedown-defense bonus were
            # all removed. "Nothing writes to a stat after its roll."
            _fdata['age'] = int(fighter.age)
            _fdata['country'] = str(fighter.country)
            # WORLDGEN-LADDER1 provenance is NOT written into game
            # state. role / generational / target_rating /
            # creating_path live only on the in-memory GeneratedFighter;
            # harness scripts wrap generate_fighter from outside to
            # observe them. Shipped code does not persist test
            # bookkeeping into _fighter_data.
            # Per-fighter potential ceiling — read by the training loop
            # (_diminishing_gain) and the AI dev loop (_advance_ai_fighter_
            # training). Fall back to skill_rating+8 for any fighter that
            # somehow predates the potential_ceiling field on GeneratedFighter.
            _fdata['potential'] = int(getattr(fighter, 'potential_ceiling',
                                              int(fighter.skill_rating) + _cb.POTENTIAL_PERSIST_FALLBACK_ABOVE_RATING))
            # Ship K2: persist body_frame + natural_weight_class
            _fdata['body_frame'] = int(getattr(fighter, 'body_frame', _cb.BODY_FRAME_PERSIST_DEFAULT))
            _fdata['natural_weight_class'] = str(getattr(
                fighter, 'natural_weight_class', fighter.weight_class))
            # LABELS1 PIECE C: carry the height and reach the generator
            # already rolled onto _fighter_data as the strings the profile
            # page expects. No new random draw — reuses the int-cm values
            # on GeneratedFighter. New worlds only; a fighter whose _fdata
            # has no height/reach key keeps today's default (the
            # _convert_real_fighter fallback at game_bridge.py:7673-7674).
            _h_cm = int(getattr(fighter, 'height', 0) or 0)
            _r_cm = int(getattr(fighter, 'reach', 0) or 0)
            if _h_cm > 0:
                _total_in = int(round(_h_cm / _cb.CM_PER_INCH))
                _ft = _total_in // _cb.INCHES_PER_FOOT
                _in = _total_in % _cb.INCHES_PER_FOOT
                _fdata['height'] = f"{_ft}'{_in}\""
            if _r_cm > 0:
                _fdata['reach'] = f"{int(round(_r_cm / _cb.CM_PER_INCH))}\""
            # Ship K5: persist personality
            _fdata['personality'] = str(getattr(
                fighter, 'personality', 'Competitor'))

            # Ship: AI fighter trait assignment at world gen.
            # Uses the traits module's assign_traits() which handles
            # attribute-triggered + weighted random + conflict avoidance.
            # OVR-gated trait count:
            #   skill_rating >= 80 (elite): 1 or 2 traits
            #   skill_rating >= 65 (mid):   0 / 1 / 2 (mostly 1)
            #   skill_rating <  65 (raw):   0 or 1 (mostly 0)
            if TRAITS_AVAILABLE and not _fdata.get('traits'):
                try:
                    _ovr = int(getattr(fighter, 'skill_rating', _cb.TRAIT_OVR_FALLBACK))
                    if _ovr >= _cb.TRAIT_ELITE_OVR_THRESHOLD:
                        _n = random.choices(list(_cb.TRAIT_ELITE_CHOICES), weights=list(_cb.TRAIT_ELITE_WEIGHTS))[0]
                    elif _ovr >= _cb.TRAIT_MID_OVR_THRESHOLD:
                        _n = random.choices(list(_cb.TRAIT_MID_CHOICES),
                                             weights=list(_cb.TRAIT_MID_WEIGHTS))[0]
                    else:
                        _n = random.choices(list(_cb.TRAIT_RAW_CHOICES),
                                             weights=list(_cb.TRAIT_RAW_WEIGHTS))[0]

                    # Remap world-gen attribute keys to the trigger
                    # keys the traits module expects. World-gen produces
                    # iq/wrestling/accuracy; trait triggers reference
                    # fight_iq/takedowns/striking_defense. Without these
                    # remaps, Veteran Savvy / Takedown Artist / Slippery
                    # never fire via the attribute path at world gen.
                    _attr_for_traits = dict(fighter.attributes)
                    if 'iq' in _attr_for_traits and 'fight_iq' not in _attr_for_traits:
                        _attr_for_traits['fight_iq'] = _attr_for_traits['iq']
                    if 'wrestling' in _attr_for_traits and 'takedowns' not in _attr_for_traits:
                        _attr_for_traits['takedowns'] = _attr_for_traits['wrestling']
                    if 'accuracy' in _attr_for_traits and 'striking_defense' not in _attr_for_traits:
                        _attr_for_traits['striking_defense'] = _attr_for_traits['accuracy']

                    _traits = _assign_traits(_attr_for_traits, num_traits=_n)
                    _fdata['traits'] = list(_traits) if _traits else []
                except Exception as _te:
                    print(f"  ⚠️ trait assignment failed for {fighter.fighter_id}: {_te}")
                    _fdata['traits'] = []

            # GENERATOR1 PHASE B — prepend template name (identity
            # trait) to _fdata['traits'] for template fighters.
            # KIND 1 identity trait per spec §5. Prepended so display
            # code showing the first trait renders the identity.
            _template_name = getattr(fighter, 'template_name', None)
            if _template_name:
                _fdata.setdefault('traits', [])
                if _template_name not in _fdata['traits']:
                    _fdata['traits'] = [_template_name] + list(_fdata['traits'])

            # OVR-AT-SIGNING-CAPTURE1: world-creation baseline.
            # _sign_fighter_to_camp preserves this via first-write guard.
            if 'ovr_at_signing' not in _fdata:
                _fdata['ovr_at_signing'] = int(fighter.skill_rating)
                _fdata['week_signed'] = 0

            # Final-lock removed. The potential cap rule (step 6) was applied
            # inside generate_fighter already; nothing shifts stats here.
            self.game_state._fighter_data[fighter.fighter_id] = _fdata

    def _update_division_state(self, weight_class: str) -> None:
        """Update division state with champion and rankings"""
        
        if hasattr(self.game_state, 'divisions') and weight_class in self.game_state.divisions:
            division = self.game_state.divisions[weight_class]
            
            # Set champion
            champion_id = self._title_holders.get(weight_class)
            if champion_id:
                division.champion_id = champion_id
            
            # Set rankings
            if hasattr(division, 'rankings') and weight_class in self._rankings:
                division.rankings = self._rankings[weight_class][:15]
    
    def initialize_world(self) -> None:
        """
        Main entry point - initialize the entire world.
        
        Call this method to populate the game state with:
        - AI training camps
        - Fighters for all divisions
        - 2-3 years of simulated fight history AS REAL EVENTS
        - Champions and rankings
        - Amateur circuit with tournament history
        - Popularity values for all fighters
        """
        
        print("=" * 50)
        print("INITIALIZING WORLD")
        print("=" * 50)
        
        self.generate_fighters()
        self.generate_camps()
        self.assign_fighters_to_camps()
        self.generate_coaches()
        self.simulate_history()
        
        # Initialize amateur system with history
        self.simulate_amateur_history()
        
        self.populate_game_state()
        
        # Count coaches
        coach_count = sum(len(c.coach_ids) for c in self.camps.values())
        
        print("=" * 50)
        print("WORLD READY")
        print(f"  Fighters: {len(self.fighters)}")
        print(f"  Camps: {len(self.camps)}")
        print(f"  Coaches: {coach_count}")
        print(f"  Champions: {len(self._title_holders)}")
        print(f"  Events Created: {len(self._events)} (Cage Dynasty 1 - {self.get_next_event_number() - 1})")
        print(f"  Next Event: Cage Dynasty {self.get_next_event_number()}")
        if hasattr(self, '_amateur_system') and self._amateur_system:
            amateur_count = len(self._amateur_system.amateurs)
            print(f"  Amateur Fighters: {amateur_count}")
        print("=" * 50)
    
    def simulate_amateur_history(self) -> None:
        """Initialize amateur system and simulate tournament history."""
        
        if not AMATEUR_AVAILABLE:
            print("Amateur system not available, skipping...")
            return
        
        print("Initializing amateur circuit...")
        
        try:
            self._amateur_system = create_amateur_system()
            
            # Calculate months of history based on total history weeks
            if self.history_weeks >= 156:  # 3 years
                amateur_months = 12
            elif self.history_weeks >= 104:  # 2 years
                amateur_months = 9
            else:
                amateur_months = 6
            
            # Simulate amateur history
            history_summary = self._amateur_system.simulate_history(
                num_months=amateur_months,
                start_week=max(1, self.history_weeks - (amateur_months * 4)),
                verbose=True,
            )
            
            print(f"  Amateur tournaments: {history_summary['tournaments_run']}")
            print(f"  Amateur fights: {history_summary['fights_simulated']}")
            print(f"  Pro graduates: {len(history_summary['pro_graduates'])}")
            
            self._pro_graduates = history_summary['pro_graduates']
            
        except Exception as e:
            print(f"  Amateur system error: {e}")
            self._amateur_system = None
    
    def get_amateur_system(self):
        """Return the amateur system for use by CLI."""
        return getattr(self, '_amateur_system', None)
    
    def get_pro_graduates(self) -> List[Dict[str, Any]]:
        """Get list of amateurs who recently turned pro."""
        return getattr(self, '_pro_graduates', [])


# ============================================================================
# CONVENIENCE FUNCTION
# ============================================================================

def initialize_world(game_state, history_years: float = 2.5,
                     history_weeks: Optional[int] = None,
                     bridge=None) -> WorldInitializer:
    """
    Convenience function to initialize the game world.

    Args:
        game_state: The GameState to populate
        history_years: Years of history to simulate (default 2.5)
        history_weeks: Explicit weeks-of-history override. When passed,
            takes precedence over history_years — avoids float→int
            precision loss (60/52 * 52 truncates to 59, etc.).
        bridge: Optional GameBridge handle (threaded into WorldInitializer
            so sim-time state like AI camp equipment can be surfaced back).

    Returns:
        The WorldInitializer instance (for inspection if needed)
    """
    if history_weeks is None:
        history_weeks = int(history_years * 52)

    initializer = WorldInitializer(
        game_state=game_state,
        history_weeks=history_weeks,
        bridge=bridge,
    )
    
    initializer.initialize_world()
    
    return initializer


# ============================================================================
# EXPORTS
# ============================================================================

__all__ = [
    # Classes
    "WorldInitializer",
    "FighterGenerator", 
    "CampGenerator",
    "HistorySimulator",
    
    # Data structures
    "GeneratedFighter",
    "GeneratedCamp",
    "SimulatedFight",
    "SimulatedEvent",
    
    # Functions
    "initialize_world",
    "calculate_starting_popularity",
    "calculate_popularity_change",
    "calculate_star_power",
    "is_main_event_worthy",
    
    # Constants
    "WEIGHT_CLASSES",
    "COUNTRY_NAMES",
    "TIER_STARTING_POPULARITY",
    "POPULARITY_WIN",
    "POPULARITY_FINISH_BONUS",
    "POPULARITY_TITLE_WIN",
]
