from cli import parser, prettify
from roller import roll
from storage import read_ops, read_players, write_players

def main():
    args = parser()
    operators = read_ops()
    players = read_players()
    picks = roll(args.side, operators, players)
    print(prettify(picks))

    if not args.dry_run:
        write_players(players)

if __name__ == '__main__':
    main()