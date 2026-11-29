## What does this PR do?
<!-- One or two sentences. Link the issue: "Closes #12" -->

## How was it tested?
- [ ] `make test` passes (lint + pytest)
- [ ] `make up && make smoke` passes
- [ ] (if infra changed) `make resilience` passes

## Checklist (see docs/review-checklist.md)
- [ ] No passwords, tokens or personal data in the code or commits
- [ ] README / docs updated if behaviour or commands changed
- [ ] Small, focused change (one topic per PR)

## QA and Data Safety
- [ ] No existing backup files are accidentally deleted
- [ ] Database changes have a safe rollback plan
- [ ] Backup and restore verified if affected
- [ ] Regression tests added for changed behaviour
- [ ] At least one concrete reviewer comment
- [ ] Test results attached to the PR
