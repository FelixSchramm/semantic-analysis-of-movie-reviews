# Plan: fix and re-execute the notebook (#1)

1. Add a static regression test for the committed notebook -> verify: it fails on the old one.
2. Replace the legacy Keras cells with a short walkthrough on the existing `src/` APIs
   (preprocessing, one-worker training) -> verify: no interactive download, no app writes.
3. Execute in the project environment -> verify: exit 0, increasing execution counts, no errors.
4. Document the dataset fallback -> verify: the command recovers the file in a fresh clone.

Evaluation and visualization stay with #12.
