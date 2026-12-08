from test.bases import WorldTestBase

from .. import MagicalQuestWorld
from ..names import GAME_NAME


class MagicalQuestTestBase(WorldTestBase):
    game = GAME_NAME
    world: MagicalQuestWorld
