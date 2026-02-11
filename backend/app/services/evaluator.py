from typing import List, Tuple
from app.core.sandbox import run_test_cases, TestResult


class Evaluator:
    """
    Evaluates submitted code against test cases.
    Deterministic evaluation - no magic or heuristics.
    """

    def evaluate(
        self, code: str, test_cases: List[dict]
    ) -> Tuple[bool, List[TestResult]]:
        """
        Run code against test cases and return (all_passed, results).
        """
        if not code.strip():
            return False, []

        return run_test_cases(code, test_cases)

    def calculate_pass_ratio(self, results: List[TestResult]) -> float:
        """Calculate the ratio of passed tests."""
        if not results:
            return 0.0
        passed = sum(1 for r in results if r.passed)
        return passed / len(results)
