"""Run the three included example cases."""

from pathlib import Path

from grounded_or_not import check_answer


ROOT = Path(__file__).parent
for case in ("supported", "unsupported", "partial"):
    folder = ROOT / "examples" / case
    policy = (folder / "policy.txt").read_text(encoding="utf-8")
    answer = (folder / "answer.txt").read_text(encoding="utf-8")
    print(f"\n=== {case.title()} example ===")
    for number, result in enumerate(check_answer(policy, answer), 1):
        print(f"{number}. [{result.verdict.value}] {result.claim}")
        print(f"   Explanation: {result.explanation}")
        print(f"   Policy evidence: {result.evidence or 'None found'}")
