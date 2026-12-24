---
next_role: REVIEWER
current_issue: 1
current_pr: 30
integration_branch: agents/notebook-evaluation
issues: [1, 12]
---

# HANDOVER

Living handover document for the autonomous multi-CLI relay (configurable CLI cascade per role).
Updated after every completed Worker and Reviewer session. Keep it short: settled decisions go to `docs/decisions.md`.

## Done

- (nothing yet — relay initialized)

## In progress

- Issue #1: PR #30 (`issue-1-notebook-rerun`) awaits review.

## Next step

- Review PR #30 as `REVIEWER`.

## Open questions / decisions taken

- No open questions. Settled decisions: `docs/decisions.md`.

## Known pitfalls

- Never force-push `agents/notebook-evaluation`.
- Issue PRs target `agents/notebook-evaluation`, not the default branch; the reviewer closes issues manually after merging.
- `tests/test_notebook.py` checks committed outputs: re-execute `code.ipynb` after editing it.
