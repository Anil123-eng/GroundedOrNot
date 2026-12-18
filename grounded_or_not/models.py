"""Result types used by the checker and command line."""

from dataclasses import dataclass
from enum import Enum


class Verdict(str, Enum):
    SUPPORTED = "SUPPORTED"
    NOT_SUPPORTED = "NOT_SUPPORTED"
    PARTIALLY_SUPPORTED = "PARTIALLY_SUPPORTED"


@dataclass
class ClaimResult:
    claim: str
    verdict: Verdict
    explanation: str
    evidence: str
