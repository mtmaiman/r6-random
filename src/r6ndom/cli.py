import argparse

from models import Pick, Side

SIDES = {'a': Side.ATTACK, 'd': Side.DEFENSE}

def parser(argv: list[str] | None = None) -> argparse.Namespace:
    p = argparse.ArgumentParser(prog = 'r6ndom', description = 'Randomize Rainbow Six Siege operators and loadouts.')
    p.add_argument('side', nargs = '?', default = 'a', choices = SIDES, type = str.lower,
                   help = 'a = attack (default), d = defense')
    p.add_argument('-n', '--dry-run', action = 'store_true',
                   help = "roll without saving, so cooldowns aren't affected")
    args = p.parse_args(argv)
    args.side = SIDES[args.side]
    return args

def prettify(picks: list[Pick]) -> str:
    rows = [(p.player, p.operator, p.primary, p.secondary) for p in picks]
    widths = [max(len(row[i]) for row in rows) for i in range(4)]
    
    return '\n'.join(
        '  '.join(cell.ljust(w) for cell, w in zip(row, widths)).rstrip()
        for row in rows
    )