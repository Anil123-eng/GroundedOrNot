"""A small deterministic policy-grounding checker."""

from .checker import check_answer
from .models import ClaimResult, Verdict

__all__ = ["ClaimResult", "Verdict", "check_answer"]
