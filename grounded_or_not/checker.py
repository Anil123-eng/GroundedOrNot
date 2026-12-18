"""Explainable, standard-library-only claim matching."""

import re

from .claims import WORD, split_claims
from .models import ClaimResult, Verdict

STOP_WORDS = {
    "a", "an", "the", "is", "are", "was", "were", "be", "been", "being",
    "to", "of", "in", "on", "at", "for", "from", "by", "with", "as",
    "and", "or", "but", "while", "that", "this", "it", "its", "up", "per",
}
NEGATIONS = {"not", "no", "never", "neither", "nor", "cannot", "can't", "n't", "unless", "without"}
DETAIL = re.compile(r"\$\s?\d[\d,]*(?:\.\d+)?|\b\d[\d,]*(?:\.\d+)?\s?%?|\b(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|jul(?:y)?|aug(?:ust)?|sep(?:tember)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)\s+\d{1,2}(?:,?\s+\d{4})?\b|\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b", re.IGNORECASE)


def _tokens(text: str) -> set[str]:
    return {word.casefold() for word in WORD.findall(text) if word.casefold() not in STOP_WORDS}


def _details(text: str) -> set[str]:
    return {re.sub(r"\s+", "", item.casefold()).replace(",", "") for item in DETAIL.findall(text)}


def _negations(text: str) -> set[str]:
    words = {word.casefold() for word in WORD.findall(text)}
    found = words & NEGATIONS
    if re.search(r"\w+n['’]t\b", text, re.IGNORECASE):
        found.add("n't")
    return found


def _score(claim: str, sentence: str) -> float:
    claim_words, sentence_words = _tokens(claim), _tokens(sentence)
    if not claim_words or not sentence_words:
        return 0.0
    return len(claim_words & sentence_words) / len(claim_words)


def verify_claim(claim: str, policy: str) -> ClaimResult:
    sentences = [part.strip() for part in SENTENCE_SPLIT.split(policy) if part.strip()]
    ranked = sorted(((_score(claim, sentence), sentence) for sentence in sentences), reverse=True)
    score, evidence = ranked[0] if ranked else (0.0, "")
    claim_details, evidence_details = _details(claim), _details(evidence)
    claim_negations, evidence_negations = _negations(claim), _negations(evidence)

    if score < 0.25 or not evidence:
        verdict = Verdict.NOT_SUPPORTED
        explanation = "No meaningful matching policy evidence was found."
        evidence = ""
    elif (claim_details - evidence_details) or (evidence_details - claim_details) or claim_negations != evidence_negations:
        # A changed or absent key detail is not safe to call supported. If the
        # topic is otherwise relevant, the policy still supports part of it.
        verdict = Verdict.PARTIALLY_SUPPORTED
        explanation = "The policy matches the topic, but a number, date, amount, or negation differs or is missing."
    elif score >= 0.75:
        verdict = Verdict.SUPPORTED
        explanation = "The claim's key terms and extracted details match the policy evidence."
    else:
        verdict = Verdict.PARTIALLY_SUPPORTED
        explanation = "Some claim terms match, but the policy does not establish the whole claim."
    return ClaimResult(claim, verdict, explanation, evidence)


SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+")


def check_answer(policy: str, answer: str) -> list[ClaimResult]:
    """Split an answer into claims and verify each against policy text."""
    return [verify_claim(claim, policy) for claim in split_claims(answer)]
