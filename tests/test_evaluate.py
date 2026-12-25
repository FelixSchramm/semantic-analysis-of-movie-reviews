"""Tests for the analogy evaluation on hand-made vectors."""

from pathlib import Path

import pytest
from gensim.models import KeyedVectors

from src.evaluate import ANALOGY_PATH, evaluate_analogies


def _vectors() -> KeyedVectors:
    """Build vectors where "queen" is only the second-best answer to man:woman :: king:?.

    :return: a five-word, three-dimensional vocabulary.
    """
    wv = KeyedVectors(vector_size=3)
    wv.add_vectors(
        ["man", "woman", "king", "queen", "throne"],
        [[1, 0, 0], [0, 1, 0], [0, 0, 1], [0, 1, 1], [-1, 1, 1]],
    )
    return wv


def _questions(tmp_path: Path, *lines: str) -> Path:
    """Write an analogy file with one section.

    :param tmp_path: directory for the file.
    :param lines: the question lines.
    :return: path of the file.
    """
    path = tmp_path / "questions.txt"
    path.write_text("\n".join([": family", *lines]) + "\n", encoding="utf-8")
    return path


def test_scores_top_n_and_counts_oov(tmp_path):
    """OOV questions are skipped and counted, malformed lines ignored, capitalised words match."""
    path = _questions(
        tmp_path,
        "Man Woman King Queen",
        "man woman king throne",
        "man woman king emperor",
        "man woman king",
    )

    result = evaluate_analogies(_vectors(), path, topn=2)

    assert result == {
        "total": 3,
        "covered": 2,
        "oov": 1,
        "coverage": 2 / 3,
        "top1_accuracy": 0.5,
        "topn_accuracy": 1.0,
    }


def test_answer_outside_top_n_is_a_miss(tmp_path):
    """The second-best word does not count with a single candidate."""
    path = _questions(tmp_path, "man woman king queen")

    assert evaluate_analogies(_vectors(), path, topn=1)["topn_accuracy"] == 0.0


def test_nothing_covered_reports_zero_accuracy(tmp_path):
    """A vocabulary that covers no question does not divide by zero."""
    path = _questions(tmp_path, "paris france rome italy")

    result = evaluate_analogies(_vectors(), path)

    assert (result["covered"], result["coverage"], result["topn_accuracy"]) == (0, 0.0, 0.0)


@pytest.mark.parametrize("section", [": capital-common-countries", ": gram9-plural-verbs"])
def test_default_questions_ship_with_gensim(section):
    """The standard question set is available without a download."""
    assert section in Path(ANALOGY_PATH).read_text(encoding="utf-8")
