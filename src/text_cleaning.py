from __future__ import annotations

import re

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize


def _ensure_nltk_resources() -> None:
    try:
        stopwords.words("english")
    except LookupError:
        nltk.download("stopwords", quiet=True)

    try:
        word_tokenize("ping")
    except LookupError:
        nltk.download("punkt_tab", quiet=True)
        try:
            word_tokenize("ping")
        except LookupError:
            nltk.download("punkt", quiet=True)


_ensure_nltk_resources()
_ENGLISH_STOPWORDS: frozenset[str] = frozenset(stopwords.words("english"))


def clean_text(headline: str) -> list[str]:
    """
    Preprocess a headline: lowercase, strip punctuation, tokenize, drop stopwords.

    Args:
        headline: Raw headline text.

    Returns:
        List of cleaned word tokens (non-stopwords).
    """
    text = headline.lower()
    text = re.sub(r"[^\w\s]", " ", text)
    tokens = word_tokenize(text)
    return [w for w in tokens if w and w not in _ENGLISH_STOPWORDS]
