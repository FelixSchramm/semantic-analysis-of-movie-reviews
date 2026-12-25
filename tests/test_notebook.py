"""Static checks that the committed notebook comes from a clean top-to-bottom run."""

import json
import re
from pathlib import Path

NOTEBOOK = Path(__file__).resolve().parents[1] / "code.ipynb"


def _code_cells() -> list[dict]:
    """Return the code cells of the committed notebook.

    :return: the code cells in notebook order.
    """
    cells = json.loads(NOTEBOOK.read_text(encoding="utf-8"))["cells"]
    return [cell for cell in cells if cell["cell_type"] == "code"]


def test_execution_counts_are_strictly_increasing():
    """Every code cell was executed, in order."""
    counts = [cell["execution_count"] for cell in _code_cells()]
    assert counts
    assert None not in counts
    assert counts == sorted(set(counts))


def test_no_error_outputs():
    """No traceback is committed."""
    outputs = [output for cell in _code_cells() for output in cell["outputs"]]
    assert [o for o in outputs if o["output_type"] == "error"] == []


def test_sources_compile_and_do_not_block():
    """Cells are valid Python and never open the interactive NLTK downloader."""
    for cell in _code_cells():
        source = "".join(cell["source"])
        compile(source, str(NOTEBOOK), "exec")
        assert not re.search(r"nltk\.download\(\s*\)", source)
