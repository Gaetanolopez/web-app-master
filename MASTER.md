# Master plan — MVP first

## Entry points

| Command | Instructions |
|---|---|
| Initialise Guilds AI Free App: [idea] | [Guilds AI Free Apps profile](GUILDS_FREE_APPS.md), then product research |
| Initialise Web App | [Product research](prompts/product.md) |
| Continue | Next ready task across the MVP workflow |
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

## Optional product mode

For the explicit `Initialise Guilds AI Free App: [idea]` command, read and activate [GUILDS_FREE_APPS.md](GUILDS_FREE_APPS.md) in the copied project repository. On every continuation, check `config.json` for `project.product_mode == guilds_free_apps` and apply that profile before the relevant workflow. Keep `workflow.mode` as `private_mvp`; default commercial projects and the existing approval gates are unchanged.

## Default: private MVP

Build a useful, demonstrable app before investing in production preparation. Capture the idea and essential scope; treat ordinary reversible implementation choices as delegated. Pick the simplest stack, sketch the primary flows, implement working features and smoke-test them. Product, architecture and design may be completed in one pass and development may proceed in the same turn. Use local or genuinely access-restricted free previews with synthetic data. Do not require separate approvals for routine plans, design decisions, every feature, or every task.

## Execution

Read this file, AGENTS.md, config.json, roadmap.json, progress.json and relevant prompts. Confirm repository, current branch and scope. Use actual code and recorded evidence. Prioritise the core P01 → A01/U01 → D01 → T01 → V01 path; optional commercial research must not delay it. Continue through ready related tasks within the current turn and tools, without asking for another Continue at each checkpoint. Batch related reversible changes on a branch; a sole writer can use one PR per coherent milestone instead of per feature. Respect existing repository protection and required checks; never bypass them. For private MVP integration, no separate owner review is required by this workflow unless existing repository rules or risk require it. Record concise progress, actual test results, next action and material assumptions. Recheck the base before integrating; never claim an unmerged proposal is merged, or unrun tests are passed. If testing is unavailable, mark it unverified and continue independent safe work. Fix failures affecting the current feature before declaring it working. No unattended execution is implied.

## Owner decision and production preparation

After a working, functionally tested private MVP, present the demo and known limitations. V01 records the owner's explicit decision to proceed to production preparation; set approvals.production_preparation=true only on that decision. If not approved, iterate or archive without spending time on release hardening. S01 and R01 must remain gated by that decision. Full threat modelling, security audit, comprehensive regression, launch documentation, production monitoring, scaling, legal/compliance review where applicable, and recovery rehearsal belong here. Resolve release-blocking findings and verify access controls and rollback. Public launch, real billing, real customer data, DNS changes, destructive migrations and expenditure remain separately approval-gated. Production preparation is not permission to launch.

## Coordination

Use one integration writer per path; no force push, conflicting writes or fabricated evidence. Separate workflow chats are optional. Keep lightweight progress in GitHub; use issues when helpful, not as mandatory ceremony for every private MVP task. Notify the owner when the MVP is ready for evaluation or genuinely blocked. Preserve repository and cost boundaries at all stages.
