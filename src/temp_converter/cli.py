"""Command-line interface.

This is the I/O edge of the program. It parses arguments, calls the pure
`convert` function, and prints the result. All real logic lives in converter.py
so it can be tested without touching argv or stdout.
"""

from __future__ import annotations

import argparse
import logging
import sys
from collections.abc import Sequence

from temp_converter.converter import Scale, TemperatureError, convert

logger = logging.getLogger(__name__)


def build_parser() -> argparse.ArgumentParser:
    """Construct the argument parser."""
    parser = argparse.ArgumentParser(
        prog="temp-converter",
        description="Convert a temperature between Celsius, Fahrenheit, and Kelvin.",
    )
    parser.add_argument("value", type=float, help="The temperature value to convert.")
    parser.add_argument(
        "--from",
        dest="source",
        required=True,
        choices=[s.value for s in Scale],
        help="Source scale: C, F, or K.",
    )
    parser.add_argument(
        "--to",
        dest="target",
        required=True,
        choices=[s.value for s in Scale],
        help="Target scale: C, F, or K.",
    )
    parser.add_argument("-v", "--verbose", action="store_true", help="Enable debug logging.")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Entry point. Returns a process exit code (0 = success)."""
    args = build_parser().parse_args(argv)
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.WARNING,
        format="%(levelname)s %(name)s: %(message)s",
    )

    source = Scale(args.source)
    target = Scale(args.target)
    logger.debug("Converting %s from %s to %s", args.value, source, target)

    try:
        result = convert(args.value, source, target)
    except TemperatureError as exc:
        # Fail loudly with a clear, user-facing message — not a traceback.
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(f"{result:.2f}{target.value}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
