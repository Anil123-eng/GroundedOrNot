import unittest

from grounded_or_not import Verdict, check_answer
from grounded_or_not.claims import split_claims


class ClaimSplittingTests(unittest.TestCase):
    def test_splits_compound_clauses(self):
        self.assertEqual(
            split_claims("Travel is reimbursed, but meals are excluded while lodging is covered."),
            ["Travel is reimbursed", "meals are excluded", "lodging is covered."],
        )


class VerificationTests(unittest.TestCase):
    def test_supported_claim(self):
        results = check_answer("Airfare is capped at $500.", "Airfare is capped at $500.")
        self.assertEqual(results[0].verdict, Verdict.SUPPORTED)
        self.assertIn("$500", results[0].evidence)

    def test_unrelated_claim(self):
        result = check_answer("Travel reimbursement is available.", "Employees receive a meal allowance.")[0]
        self.assertEqual(result.verdict, Verdict.NOT_SUPPORTED)
        self.assertEqual(result.evidence, "")

    def test_mismatched_amount_is_not_fully_supported(self):
        result = check_answer("Airfare is capped at $500.", "Airfare is capped at $700.")[0]
        self.assertEqual(result.verdict, Verdict.PARTIALLY_SUPPORTED)

    def test_negation_difference_is_not_fully_supported(self):
        result = check_answer("Meals are not reimbursed.", "Meals are reimbursed.")[0]
        self.assertEqual(result.verdict, Verdict.PARTIALLY_SUPPORTED)

    def test_examples_have_expected_verdicts(self):
        from pathlib import Path

        root = Path(__file__).parents[1] / "examples"
        expected = {"supported": Verdict.SUPPORTED, "unsupported": Verdict.NOT_SUPPORTED, "partial": Verdict.SUPPORTED}
        for case, verdict in expected.items():
            policy = (root / case / "policy.txt").read_text(encoding="utf-8")
            answer = (root / case / "answer.txt").read_text(encoding="utf-8")
            results = check_answer(policy, answer)
            if case == "partial":
                self.assertEqual([item.verdict for item in results], [Verdict.SUPPORTED, Verdict.PARTIALLY_SUPPORTED])
            else:
                self.assertTrue(results)
                self.assertTrue(all(item.verdict == verdict for item in results))


if __name__ == "__main__":
    unittest.main()
