from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / 'data'
OPERATORS_FILE = DATA_DIR / 'operators.json'
VAR_DIR = ROOT / 'var'
PLAYERS_FILE = VAR_DIR / 'players.json'