"""CLI and output actions for the day-after-payday wallet entry generator."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

from thinking_module import (
    CANDIDATE_DRAFTS,
    MAX_UTF8_BYTES,
    generate_line,
    validate_line,
)

DEFAULT_OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(line: str, output_path: Path) -> Path:
    """Validate and write a single-line UTF-8 entry to output_path."""
    validated = validate_line(line)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(validated, encoding="utf-8")
    return output_path


def run_non_interactive(output_path: Path, seed: int | None = None) -> int:
    """Generate a validated line and write it directly to output_path."""
    line = generate_line(seed=seed)
    written_path = write_entry(line, output_path)
    byte_len = len(line.encode("utf-8"))
    print(f"Wrote entry ({byte_len}/{MAX_UTF8_BYTES} UTF-8 bytes) to {written_path}")
    return 0


def run_interactive(output_path: Path, seed: int | None = None) -> int:
    """Let the user review, cycle/regenerate, or save the wallet line."""
    draft_index = 0
    current_seed = seed
    while True:
        if current_seed is not None:
            line = generate_line(seed=current_seed)
        else:
            line = generate_line(index=draft_index)
        byte_len = len(line.encode("utf-8"))
        print()
        print(line)
        print(f"[{len(line)} chars | {byte_len}/{MAX_UTF8_BYTES} UTF-8 bytes]")

        try:
            choice = input("Action: [s]ave, [r]egenerate, [q]uit (default: s): ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\nCancelled without writing.")
            return 1

        if choice in ("", "s", "save", "y", "yes"):
            written_path = write_entry(line, output_path)
            print(f"Saved entry to {written_path}")
            return 0
        if choice in ("r", "regen", "regenerate"):
            if current_seed is not None:
                current_seed += 1
            else:
                draft_index = (draft_index + 1) % len(CANDIDATE_DRAFTS)
            continue
        if choice in ("q", "quit", "n", "no"):
            print("Exited without writing.")
            return 0

        print("Unrecognized choice. Enter 's', 'r', or 'q'.")


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line argument parser."""
    parser = argparse.ArgumentParser(
        description=(
            "Generate one honest, deadpan line from your wallet the day after payday."
        )
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_PATH,
        help="Destination file path (default: /output/entry.txt).",
    )
    parser.add_argument(
        "-i",
        "--interactive",
        action="store_true",
        help="Review and optionally regenerate the line before saving.",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Optional integer seed for reproducible generation.",
    )
    return parser


def run(argv: list[str] | None = None) -> int:
    """Parse CLI arguments and execute the selected mode."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.interactive:
        return run_interactive(output_path=args.output, seed=args.seed)
    return run_non_interactive(output_path=args.output, seed=args.seed)


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
