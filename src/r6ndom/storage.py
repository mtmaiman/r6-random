import os
import json
import shutil
import tempfile
from pathlib import Path

from models import Operator, Player, Side, Squad, Weapon
from paths import OPERATORS_FILE, PLAYERS_FILE

OPERATORS_VERSION = 2
PLAYERS_VERSION = 1

def _read_json(path: Path, version: int) -> dict:
    with open(path, encoding = 'utf-8') as file:
        data = json.load(file)

    if data.get('version') != version:
        raise ValueError(f'{path}: unsupported version {data.get("version")!r}, expected {version}')

    return data

def _weapons(path: Path, operator: str, guns: dict[str, float]) -> tuple[Weapon, ...]:
    for name, weight in guns.items():
        if not isinstance(weight, (int, float)) or weight <= 0:
            raise ValueError(f'{path}: {operator} {name!r} needs a weight above 0, got {weight!r}')

    return tuple(Weapon(name, weight) for name, weight in guns.items())

def read_ops(path: Path = OPERATORS_FILE) -> dict[Side, list[Operator]]:
    data = _read_json(path, OPERATORS_VERSION)
    return {
        side: [
            Operator(name, side, _weapons(path, name, guns['primaries']), _weapons(path, name, guns['secondaries']))
            for name, guns in data[side.value].items()
        ]
        for side in Side
    }

def read_players(path: Path = PLAYERS_FILE) -> Squad:
    data = _read_json(path, PLAYERS_VERSION)
    players = [
        Player(
            name = name,
            unlocked = {side: list(entry['unlocked'][side.value]) for side in Side},
            history = {side: list(entry['history'][side.value]) for side in Side},
        )
        for name, entry in data['players'].items()
    ]
    return Squad(version = data['version'], cooldown = data['settings']['cooldown'], players = players)

def write_players(squad: Squad, path: Path = PLAYERS_FILE) -> None:
    data = {
        'version': squad.version,
        'settings': {'cooldown': squad.cooldown},
        'players': {
            p.name: {
                'unlocked': {side.value: p.unlocked[side] for side in Side},
                'history': {side.value: p.history[side] for side in Side},
            }
            for p in squad.players
        },
    }
    _write_atomic(path, json.dumps(data, indent = 4) + '\n')

def _write_atomic(path: Path, text: str) -> None:
    path.parent.mkdir(parents = True, exist_ok = True)
    fd, tmp = tempfile.mkstemp(dir = path.parent, prefix = path.name, suffix = '.tmp')

    try:
        with os.fdopen(fd, 'w', encoding = 'utf-8') as f:
            f.write(text)

        if path.exists():
            shutil.copy2(path, path.with_suffix(path.suffix + '.bak'))

        os.replace(tmp, path)
    except BaseException:
        os.unlink(tmp)
        raise