---
next_role: WORKER
current_issue: 12
current_pr: null
integration_branch: agents/notebook-evaluation
issues: [1, 12]
---

# HANDOVER

Living handover document for the autonomous multi-CLI relay (configurable CLI cascade per role).
Updated after every completed Worker and Reviewer session. Keep it short: settled decisions go to `docs/decisions.md`.

## Done

- Issue #1: PR #30 merged; `code.ipynb` runs end to end on the `src/` APIs.

## In progress

- (nothing)

## Next step

- Implement #12 as `WORKER`: evaluation and visualization in `code.ipynb`, then replace the README's
  unsupported "80% top-5" claim with measured numbers.

## Open questions / decisions taken

- No open questions. Settled decisions: `docs/decisions.md`.

## Known pitfalls

- Never force-push `agents/notebook-evaluation`.
- Issue PRs target `agents/notebook-evaluation`, not the default branch; the reviewer closes issues manually after merging.
- `tests/test_notebook.py` checks committed outputs: re-execute `code.ipynb` after editing it.
