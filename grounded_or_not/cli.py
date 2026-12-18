"""Command line interface for the checker."""

import argparse
from pathlib import Path

from .checker import check_answer


def main() -> None:
    parser = argparse.ArgumentParser(description="Check answer claims against a policy text file.")
    parser.add_argument("--policy", type=Path, required=True, help="Path to the reference policy")
    parser.add_argument("--answer", type=Path, required=True, help="Path to the generated answer")
    args = parser.parse_args()
    results = check_answer(args.policy.read_text(encoding="utf-8"), args.answer.read_text(encoding="utf-8"))
    for index, result in enumerate(results, start=1):
        print(f"{index}. [{result.verdict.value}] {result.claim}")
        print(f"   Explanation: {result.explanation}")
        print(f"   Policy evidence: {result.evidence or 'None found'}")


if __name__ == "__main__":
    main()
