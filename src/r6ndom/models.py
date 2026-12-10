from dataclasses import dataclass
from enum import Enum

class Side(Enum):
    ATTACK = 'attackers'
    DEFENSE = 'defenders'

@dataclass(frozen = True)
class Weapon:
    name: str
    weight: float   # relative to the other weapons in the same slot

@dataclass(frozen = True)
class Operator:
    name: str
    side: Side
    primaries: tuple[Weapon, ...]
    secondaries: tuple[Weapon, ...]

    @property
    def has_loadout(self) -> bool:
        return bool(self.primaries and self.secondaries)

@dataclass
class Player:
    name: str
    unlocked: dict[Side, list[str]]
    history: dict[Side, list[str]]

@dataclass
class Squad:
    version: int
    cooldown: int
    players: list[Player]

@dataclass(frozen = True)
class Pick:
    player: str
    operator: str
    primary: str
    secondary: str