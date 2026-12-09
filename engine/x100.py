#!/usr/bin/env python3
"""Entry point for the 100x engine. Usage: python3 x100.py <command> [options].

Run `python3 x100.py help` for the command list. Standard library only.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from x100.cli import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
