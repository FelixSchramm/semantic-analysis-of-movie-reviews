"""Intrinsic evaluation of the word vectors with standard analogy questions.

Gensim ships Google's ``questions-words.txt``, but its evaluator only scores the first answer.
This module reuses gensim's parsing and out-of-vocabulary filtering and also scores the top
``topn`` answers.
"""

from __future__ import annotations

from pathlib import Path

from gensim.models import KeyedVectors
from gensim.test.utils import datapath

ANALOGY_PATH = datapath("questions-words.txt")


def evaluate_analogies(wv: KeyedVectors, path: str | Path = ANALOGY_PATH, topn: int = 5) -> dict:
    """Score ``a : b :: c : ?`` questions on the best answers.

    Questions containing a word outside the vocabulary are skipped and counted as OOV.

    :param wv: vectors with a lower-case vocabulary.
    :param path: question file in the ``questions-words.txt`` format.
    :param topn: number of candidates among which the expected word counts as a hit.
    :return: ``total``, ``covered`` and ``oov`` question counts, ``coverage`` (share of all
        questions) and ``top1_accuracy`` / ``topn_accuracy`` (share of the covered ones).
    """
    _, sections = wv.evaluate_word_analogies(path)
    # Gensim appends a "Total accuracy" section and returns the words upper-cased.
    top1_hits = sections[-1]["correct"]
    questions = [
        [word.lower() for word in question] for question in top1_hits + sections[-1]["incorrect"]
    ]
    topn_hits = sum(
        expected in [word for word, _ in wv.most_similar([b, c], [a], topn=topn)]
        for a, b, c, expected in questions
    )

    with open(path, encoding="utf-8") as lines:
        total = sum(not line.startswith(": ") and len(line.split()) == 4 for line in lines)

    covered = len(questions)
    return {
        "total": total,
        "covered": covered,
        "oov": total - covered,
        "coverage": covered / total,
        "top1_accuracy": len(top1_hits) / covered if covered else 0.0,
        "topn_accuracy": topn_hits / covered if covered else 0.0,
    }
