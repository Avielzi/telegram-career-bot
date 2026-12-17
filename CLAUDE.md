# telegram-career-bot

## Branches (Aviel, 2026-12-17)

- Work goes to `dev`: branch from `origin/dev` and open PRs against `dev`. GitHub's default branch is still `main`, so pass the base explicitly.
- A merge to `main` deploys or publishes, so `main` gets only batched releases: one PR from `dev` to `main` when a batch is ready. This saves releases and Actions minutes.
