# Master plan

## Entry points

| Command | Instructions |
|---|---|
| Initialise Web App | [Product research](prompts/product.md) |
| Continue Product Research | [Product research](prompts/product.md) |
| Continue Architecture | [Architecture](prompts/architecture.md) |
| Continue UI UX | [Design](prompts/design.md) |
| Continue Development | [Development](prompts/development.md) |
| Continue Testing | [Testing](prompts/testing.md) |
| Continue Security | [Security](prompts/security.md) |
| Continue Deployment | [Deployment](prompts/deployment.md) |
| Continue Monetisation | [Monetisation](prompts/monetisation.md) |
| Continue SEO Marketing | [Marketing](prompts/marketing.md) |
| Continue Maintenance | [Maintenance](prompts/maintenance.md) |

## Universal execution prompt

Read this file, AGENTS.md, config.json, roadmap.json, progress.json, the applicable prompt, current repository branch, issues and open PRs. Confirm the exact project and scope. If Continue is ambiguous, use the established conversation workflow or ask for its name. Select the earliest ready task for that workflow whose dependencies are complete. If none exists, report why. Read actual code and previous evidence, not chat memory. Claim the task on a fresh branch and record ownership in its GitHub issue (or coordinate with the sole writer when issue access is unavailable). Recheck current state immediately before writes. Execute one bounded task with available tools, write code and tests where applicable, inspect diffs, run applicable checks and record actual output. Open a PR and include a rollback plan. Update progress only with evidence: a branch proposal is review, never done; mark done after verified merge and relevant acceptance checks. Keep an event record. If connector cannot run tests, use an authorised CI or coding environment; otherwise mark blocked. Do not pretend to have run tools. Stop on failed checks, dependencies, conflicts, access limits, approvals or costs. Report task, files, tests, evidence, blocker and next task. Continue may execute successive independent units only within the current turn's limits; no unattended work is implied. Notify user at every milestone completion.

## Workflow coordination

Research owns product requirements; architecture owns ADRs, interfaces and dependency decisions; design owns design specs; development owns source and migrations; testing owns test plans and tests; security owns findings; deployment owns release procedures; monetisation owns pricing and payment specs; marketing owns public content and analytics specs; maintenance owns triage. Route fixes through development unless a scoped PR explicitly transfers ownership. Read-only work may run in parallel. Never edit the same path in concurrent branches without coordination. Reconcile latest main before merging; no force push. Use one integration writer to reconcile progress.json and roadmap.json. Issue claims are not atomic locks. If exclusive ownership cannot be established, defer writes. Never merge conflicting changes blindly.

## Lifecycle gates

Product problem and scope approved → architecture and threat model approved → accessible design and acceptance criteria → implementation and integration → passing tests and security review → preview verification → owner approval for public launch → monitored release → maintenance. Monetisation and marketing research may run early, but real billing and public distribution require approval. No task may bypass prerequisites. Repeat feature cycle as needed; audit each release for regression and scope drift.
