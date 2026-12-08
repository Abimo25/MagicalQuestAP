# The default WorldTestBase tests (every Location reachable with all Items, something reachable with none, and a
# full fill that beats the game) run once for each Starting Stage and each Game Mode below.
from .bases import MagicalQuestTestBase


class TestStartTreetops(MagicalQuestTestBase):
    options = {"game_mode": "map_fragments", "starting_stage": "treetops"}


class TestStartDarkForest(MagicalQuestTestBase):
    options = {"game_mode": "map_fragments", "starting_stage": "dark_forest"}


class TestStartFireGrotto(MagicalQuestTestBase):
    options = {"game_mode": "map_fragments", "starting_stage": "fire_grotto"}


class TestStartPetesPeak(MagicalQuestTestBase):
    options = {"game_mode": "map_fragments", "starting_stage": "petes_peak"}


class TestStartSnowyValley(MagicalQuestTestBase):
    options = {"game_mode": "map_fragments", "starting_stage": "snowy_valley"}


class TestStartPetesCastle(MagicalQuestTestBase):
    options = {"game_mode": "map_fragments", "starting_stage": "petes_castle"}


class TestOpenWorld(MagicalQuestTestBase):
    options = {"game_mode": "open_world"}


class TestLinear(MagicalQuestTestBase):
    options = {"game_mode": "linear"}


class TestVanillaProgression(MagicalQuestTestBase):
    options = {"game_mode": "vanilla_progression", "progressive_costumes": True}


class TestProgressiveNoSkaterCostume(MagicalQuestTestBase):
    options = {"progressive_costumes": True, "skater_requires_costume": False, "hard_only_box_filler": False}
