from BaseClasses import CollectionState
from Fill import distribute_items_restrictive
from worlds.AutoWorld import call_all

from ..names import item_name as I
from .bases import MagicalQuestTestBase


class EarlyTreetopsBase(MagicalQuestTestBase):
    run_default_tests = False

    def sphere_one_items(self) -> list:
        distribute_items_restrictive(self.multiworld)
        call_all(self.multiworld, "post_fill")
        state = CollectionState(self.multiworld)
        return [loc.item.name for loc in self.multiworld.get_locations(self.player)
                if loc.item and not loc.is_event and loc.can_reach(state)]


class TestEarlyTreetopsFromPetesPeak(EarlyTreetopsBase):
    # Pete's Peak has only 2 Locations reachable with no Items: the worst start.
    options = {"game_mode": "map_fragments", "starting_stage": "petes_peak", "early_treetops": True}

    def test_fragment_is_requested_early(self) -> None:
        self.assertEqual(self.multiworld.local_early_items[self.player].get(I.treetops_map_fragment), 1)

    def test_fragment_lands_in_sphere_one(self) -> None:
        for seed in range(10):
            with self.subTest(seed=seed):
                self.world_setup(seed)
                self.assertIn(I.treetops_map_fragment, self.sphere_one_items())


class TestEarlyTreetopsOff(EarlyTreetopsBase):
    options = {"game_mode": "map_fragments", "starting_stage": "petes_peak", "early_treetops": False}

    def test_fragment_not_requested(self) -> None:
        self.assertNotIn(I.treetops_map_fragment, self.multiworld.local_early_items[self.player])


class TestEarlyTreetopsStartingInTreetops(EarlyTreetopsBase):
    options = {"game_mode": "map_fragments", "starting_stage": "treetops", "early_treetops": True}

    def test_fragment_not_requested(self) -> None:
        # Already precollected: nothing to place.
        self.assertNotIn(I.treetops_map_fragment, self.multiworld.local_early_items[self.player])


class TestEarlyTreetopsOpenWorld(EarlyTreetopsBase):
    options = {"game_mode": "open_world", "early_treetops": True}

    def test_fragment_not_requested(self) -> None:
        self.assertNotIn(I.treetops_map_fragment, self.multiworld.local_early_items[self.player])


class TestEarlyTreetopsInStartInventory(EarlyTreetopsBase):
    options = {"game_mode": "map_fragments", "starting_stage": "fire_grotto", "early_treetops": True,
               "start_inventory_from_pool": {I.treetops_map_fragment: 1}}

    def test_fragment_not_requested(self) -> None:
        self.assertNotIn(I.treetops_map_fragment, self.multiworld.local_early_items[self.player])
