# Plan: evaluation and visualization in the notebook (#12)

1. Add `src/evaluate.py`: top-5 analogy accuracy on gensim's bundled `questions-words.txt`, with
   coverage and OOV count -> verify: unit tests on hand-made vectors.
2. Add sanity checks, the analogy evaluation and a t-SNE plot (at most 3,000 vectors) to
   `code.ipynb` -> verify: full execution with monotone execution counts and no errors.
3. Replace the unsupported "80% top-5" claim in the README with the measured numbers
   -> verify: every number appears in the committed notebook output.

gensim, the app and the training code are already in place and stay unchanged.
