# Notebook and evaluation for #29

Branch `agents/notebook-evaluation` starts at 0776a19. Implement #1, then #12. Review each change here. A final combined PR to main requires separate review. Leave #29 open.

- Use the reference notebook from f378a34 selectively. Do not merge the side branch. Reuse existing src APIs with one worker. Preserve app.py and the training implementation.
- The documented dataset release returned HTTP 404. The original, tracked historical Git blob bca81ba7e3b22ef1a149537b30233c11da366c24 contains the 25,000 reviews with sentiment and review columns. A local ignored MovieReview.csv is available. If absent, recover that exact blob locally. Document a working fallback for a full clone. Do not upload a dataset or store it, trained weights or NLTK resources in a commit.
- #1 clean the notebook before executing. No app writes, interactive downloads or legacy cells. Run with the project environment and a generous cell timeout. Verify monotone execution counts and no errors. Use the existing stopwords, punkt and punkt_tab setup.
- #12 restore top-five analogy metrics with coverage, OOV count, sanity checks and a plot of at most 3,000 vectors. Use measured outputs in README. Do not assume the former 80% claim.
- Run uv run ruff check . and uv run pytest -q. Check the real full execution with uv run --with jupyter jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=1800 --inplace code.ipynb. Do not report synthetic smoke tests as full execution. Avoid raw review dumps or sensitive output in the notebook.
