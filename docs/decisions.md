# Decisions

- #1: the notebook uses the `src/` APIs with one worker; the Keras cells are gone (TensorFlow is not a dependency).
- #1: epochs come from `src.train.EPOCHS`, so the training implementation stays unchanged.
- #1: gensim's `Exception ignored in: ...our_dot_float` lines are an upstream quirk, explained in the notebook, not suppressed.
- #1: the dataset release returns 404; fallback is `git cat-file blob bca81ba7e3b22ef1a149537b30233c11da366c24 > MovieReview.csv`.
- #12: top-5 scoring lives in `src/evaluate.py` and reuses gensim's analogy parsing; the t-SNE plot samples 1,000 vectors.
- #12: "top-five analogy metrics" means gensim's bundled `questions-words.txt`, not the former five hand-picked analogies.
