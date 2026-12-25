# Notebook and evaluation for #29

Branch `agents/notebook-evaluation` starts at 0776a19. Implement #1, then #12. Review each change here. A final combined PR to main requires separate review. Leave #29 open.

- Use the reference notebook from f378a34 selectively. Do not merge the side branch. Reuse existing src APIs with one worker. Preserve app.py and the training implementation.
- The documented dataset release returned HTTP 404. The original, tracked historical Git blob bca81ba7e3b22ef1a149537b30233c11da366c24 contains the 25,000 reviews with sentiment and review columns. A local ignored MovieReview.csv is available. If absent, recover that exact blob locally. Document a working fallback for a full clone. Do not upload a dataset or store it, trained weights or NLTK resources in a commit.
- #1 clean the notebook before executing. No app writes, interactive downloads or legacy cells. Run with the project environment and a generous cell timeout. Verify monotone execution counts and no errors. Use the existing stopwords, punkt and punkt_tab setup.
- #12 restore top-five analogy metrics with coverage, OOV count, sanity checks and a plot of at most 3,000 vectors. Use measured outputs in README. Do not assume the former 80% claim.
- Run uv run ruff check . and uv run pytest -q. Check the real full execution with uv run --with jupyter jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=1800 --inplace code.ipynb. Do not report synthetic smoke tests as full execution. Avoid raw review dumps or sensitive output in the notebook.

## Learnings

- `code.ipynb` calls `src.train.train_word2vec(DATA_PATH, workers=1)`; a full run takes about 3 minutes on the Raspberry Pi 5 and repeats with identical outputs. The trained `model` stays available for later cells.
- `Exception ignored in: ...our_dot_float` lines during training are a gensim 4.4 quirk (`sdot` declared `except -1`), explained in the notebook and accepted in review; do not suppress them.
- `tests/test_notebook.py` checks the committed notebook statically (execution counts, error outputs, valid Python per cell). CI never executes the notebook, so run it in full before committing.
- `src/evaluate.py` holds `evaluate_analogies(wv, path, topn)`; gensim's own evaluator only scores the top answer, so it is reused for parsing and OOV filtering only.
- README numbers are copied by hand from notebook sections 4 to 6 and no test compares them. After any change to training or preprocessing, re-execute the notebook and update the README.
- To check the notebook without touching the committed file, add `--output-dir <tmp>` instead of `--inplace` and compare the cell outputs; they are identical on the same machine.
