---
next_role: REVIEWER
current_issue: 12
current_pr: 31
integration_branch: agents/notebook-evaluation
issues: [1, 12]
---

# HANDOVER

Living handover document for the autonomous multi-CLI relay (configurable CLI cascade per role).
Updated after every completed Worker and Reviewer session. Keep it short: settled decisions go to `docs/decisions.md`.

## Done

- Issue #1: PR #30 merged; `code.ipynb` runs end to end on the `src/` APIs.

## In progress

- Issue #12: PR #31 (branch `issue-12-evaluation`) is open and CI passes.

## Next step

- Review PR #31 as `REVIEWER`.

## Open questions / decisions taken

- Assumption to check in review: "top-five analogy metrics" means gensim's `questions-words.txt`,
  not the former five hand-picked analogies. Settled decisions: `docs/decisions.md`.

## Known pitfalls

- Never force-push `agents/notebook-evaluation`.
- Issue PRs target `agents/notebook-evaluation`, not the default branch; the reviewer closes issues manually after merging.
- `tests/test_notebook.py` checks committed outputs: re-execute `code.ipynb` after editing it.
