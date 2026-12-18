"""Sentence and simple compound-claim splitting."""

import re


SENTENCE_END = re.compile(r"(?<=[.!?])\s+")
CONJUNCTION = re.compile(r"\s+(and|but|while)\s+", re.IGNORECASE)
WORD = re.compile(r"[a-z0-9]+(?:['’][a-z]+)?", re.IGNORECASE)


def split_claims(answer: str) -> list[str]:
    """Split sentences, then split clauses at common conjunctions.

    This intentionally uses a simple rule: a conjunction is a boundary when
    both sides contain at least two words. It may still split unusual prose.
    """
    claims: list[str] = []
    for sentence in SENTENCE_END.split(answer.strip()):
        for part in CONJUNCTION.split(sentence):
            if part.casefold() in {"and", "but", "while"}:
                continue
            part = part.strip(" \t,;:")
            if len(WORD.findall(part)) >= 2:
                claims.append(part)
    return claims
