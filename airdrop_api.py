#!/usr/bin/env python3
"""Entry point: python3 airdrop_api.py <command> [args] (see src/cli.py)."""
import sys

from src.cli import main

if __name__ == "__main__":
    sys.exit(main())
