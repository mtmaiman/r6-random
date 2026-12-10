import random

from models import Operator, Pick, Player, Side, Squad, Weapon

class RollError(Exception):
    """A player has no operator left to pick."""

def eligible(operators: list[Operator], player: Player, side: Side, cooldown: int, taken: set[str]) -> list[Operator]:
    unlocked = set(player.unlocked[side])
    recent = set(player.history[side][:cooldown])
    return [
        op for op in operators
        if op.name in unlocked
        and op.name not in recent
        and op.name not in taken
        and op.has_loadout
    ]

def pick_weapon(weapons: tuple[Weapon, ...], rng: random.Random) -> str:
    return rng.choices(weapons, weights = [w.weight for w in weapons])[0].name

def pick_loadout(op: Operator, rng: random.Random) -> tuple[str, str]:
    return pick_weapon(op.primaries, rng), pick_weapon(op.secondaries, rng)

def roll(side: Side, operators: dict[Side, list[Operator]], squad: Squad, rng: random.Random | None = None) -> list[Pick]:
    rng = rng or random.Random()
    taken: set[str] = set()
    picks: dict[str, Pick] = {}
    order = squad.players[:]
    rng.shuffle(order)

    for player in order:
        pool = eligible(operators[side], player, side, squad.cooldown, taken)

        if not pool:
            raise RollError(f'{player.name} has no eligible {side.value} left')

        op = rng.choice(pool)
        primary, secondary = pick_loadout(op, rng)
        taken.add(op.name)
        picks[player.name] = Pick(player.name, op.name, primary, secondary)

    for player in squad.players:
        history = player.history[side]
        history.insert(0, picks[player.name].operator)
        del history[squad.cooldown:]

    return [picks[p.name] for p in squad.players]