"""Command line interface for the airdrop research helpers."""
import sys

from . import defillama, dexscreener, geckoterminal
from .formatting import print_json

USAGE = """Usage:
  python3 -m src.cli dex-search <query>
  python3 -m src.cli dex-token <chain> <token_address>
  python3 -m src.cli gecko-trending [network]
  python3 -m src.cli gecko-new [network]
  python3 -m src.cli gecko-search <query>
  python3 -m src.cli llama-protocol <slug>
  python3 -m src.cli llama-chains
  python3 -m src.cli llama-price <id> [id ...]
"""


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv:
        print(USAGE)
        return 2
    cmd, args = argv[0], argv[1:]
    try:
        if cmd == "dex-search":
            print_json(dexscreener.search(args[0]))
        elif cmd == "dex-token":
            print_json(dexscreener.token(args[0], args[1]))
        elif cmd == "gecko-trending":
            print_json(geckoterminal.trending(args[0] if args else "solana"))
        elif cmd == "gecko-new":
            print_json(geckoterminal.new_pools(args[0] if args else "solana"))
        elif cmd == "gecko-search":
            print_json(geckoterminal.search(args[0]))
        elif cmd == "llama-protocol":
            print_json(defillama.protocol(args[0]))
        elif cmd == "llama-chains":
            print_json(defillama.chains())
        elif cmd == "llama-price":
            print_json(defillama.price(args))
        else:
            print(f"unknown command: {cmd}\n{USAGE}")
            return 2
    except Exception as exc:  # report plainly to caller
        print_json({"error": str(exc)})
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
