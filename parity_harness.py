"""Golden behavioral parity verifier for legacy-to-modern software rewrites."""

from __future__ import annotations

import unittest
from dataclasses import dataclass
from typing import Callable, Generic, Iterable, List, TypeVar

TIn = TypeVar("TIn")
TOut = TypeVar("TOut")


@dataclass
class ParityCase(Generic[TIn, TOut]):
    name: str
    payload: TIn
    expected_legacy_output: TOut


def verify_parity(
    candidate_fn: Callable[[TIn], TOut],
    cases: Iterable[ParityCase[TIn, TOut]],
) -> List[str]:
    """Runs golden vectors extracted from legacy software against a modernized rewrite."""
    mismatches: List[str] = []
    for case in cases:
        actual = candidate_fn(case.payload)
        if actual != case.expected_legacy_output:
            mismatches.append(
                f"{case.name}: expected={case.expected_legacy_output!r}, actual={actual!r}"
            )
    return mismatches


class ParityHarnessTests(unittest.TestCase):
    def test_detects_exact_parity_and_drift(self) -> None:
        cases = [
            ParityCase(name="rounding_tier_1", payload=105, expected_legacy_output=11),
            ParityCase(name="rounding_tier_2", payload=200, expected_legacy_output=20),
        ]
        # Clean modern implementation matching legacy integer ceiling-by-ten rule
        modern_impl = lambda v: (v + 9) // 10
        self.assertEqual(verify_parity(modern_impl, cases), [])

        drifted_impl = lambda v: v // 10
        drift = verify_parity(drifted_impl, cases)
        self.assertEqual(len(drift), 1)
        self.assertIn("rounding_tier_1", drift[0])


if __name__ == "__main__":
    unittest.main()
