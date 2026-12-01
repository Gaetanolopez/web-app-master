# Guilds AI Free Apps — opt-in product mode

This profile supplements MASTER.md and AGENTS.md; it does not replace the private-MVP workflow or release gates. The ordinary commercial template remains unchanged unless explicitly selected.

## Activation and persistence

In a private project repository copied from this template, use `Initialise Guilds AI Free App: [app idea]`. Confirm the target is the copied project, not the reusable template. Set `config.json` project.product_mode to `guilds_free_apps`, budget.approved_incremental_monthly to 0 and approvals.live_billing to false; keep workflow.mode as private_mvp and preserve all existing approval flags and protections. Record the selection in progress.json events. Every Continue command must check this marker and apply this profile before the relevant workflow prompt. Never enable this profile implicitly for commercial projects or modify the master template's default config when initializing an app.

## Non-negotiable requirements

- All supported features are free to every user. No subscriptions, paywalls, premium tiers, trial expiration, mandatory account or required paid third-party subscription.
- GBP 0 incremental expenditure for the owner: no paid APIs, model inference, hosting, databases, storage, domains, licenses, credits, or paid developer services. Existing subscriptions may be used within existing allowances, never upgraded or billed extra. No automatic billing, payment method requirements for metered services, or paid fallback. Free tiers are not assumed unlimited.
- Prefer offline-capable, client-side HTML/CSS/TypeScript or JavaScript, local storage/IndexedDB, Web Workers, WebAssembly, browser APIs and genuinely free, license-compatible dependencies. Local models are optional only where hardware, model license, download size and performance are acceptable. No hidden remote inference, telemetry or uploads. Never call a rules-based tool generative AI.
- If a feature cannot meet the cost or privacy constraints, implement a useful honest local alternative, reduce scope or exclude it. If no viable free design remains, stop that feature and record the blocker. Do not ask for spending approval as a routine workaround. No change of free-only business model without explicit owner decision to exit this profile.
- Use the existing Guilds AI premium dark navy, purple, fuchsia and cyan visual identity, consistent responsive navigation and accessible components. Reuse shared code where practical; do not change the live website or other apps without authorization.

## Guilds AI shared tools hub

Use the [audited Free Apps Master Catalogue](https://docs.google.com/document/d/1LeudH9lYKcSzDg4XPjC67R1lbOUImP96y856w2k-meM/edit) as the selection and scope reference. Build only shortlisted tools unless the owner explicitly approves a fresh feasibility review. The approved target architecture is one shared static Cloudflare Pages deployment at `tools.guildsai.com`, with the root as a directory and one unique `/[tool-slug]/` path per tool. Share navigation, branding and reusable components. Keep private MVP repositories separate from the shared release deployment; integrate only tested and approved tools, without exposing unreleased features. No backend, accounts or paid runtime for the shortlisted catalogue. Verify actual provider plan, free limits, licenses, privacy, security and absence of charge paths before deployment. If integration or free hosting cannot be verified, stop rather than create paid resources. Architecture approval is not DNS, public launch or live website approval.

## Product and release workflow

P01: Define the actual user problem, intended audience, content pillar, existing related Guilds AI articles, proposed free features and MVP acceptance criteria. Check current alternatives and user intent proportionally using no paid research. Document dependencies, commercial-use licenses, cost assumptions, and what cannot be offered for free.

A01/U01: Choose the simplest browser-first architecture and accessible user flows. Document a zero-cost resource inventory, free limits, model/device requirements, data storage/export/deletion, offline behavior, and safe failure behavior. Prefer a static site; use a free backend only if genuinely necessary and charges cannot occur. Fail closed or disable features at limits; never switch to paid resources. Use synthetic data in private previews.

D01/T01: Implement working features, not mockups masquerading as real functionality. Verify actual functionality, mobile/desktop layout, accessibility, input validation, data privacy, error handling, local storage and export where applicable, dependency licenses and absence of paid network calls. Record real test results and limitations.

V01/S01/R01: Preserve existing explicit production preparation and separate public launch approval gates. Before launch, verify all provider terms/quotas, no automatic charge path, privacy disclosures, dependency/model licenses, security, rollback, resource caps, and public functionality. If a guaranteed no-charge configuration cannot be verified, keep the feature local/private or exclude it. No DNS, live customer data or website changes without appropriate authorization. Do not treat approval to prepare production as launch approval.

M01: Do not run commercial pricing or billing workflows. Once P01 is done, resolve M01 as done with evidence stating "Not applicable — permanently free Guilds AI app; no billing or monetisation implemented." A Continue Monetisation command only checks and records that exclusion; it must not create paid plans or billing.

G01: Plan one canonical tool URL at `https://tools.guildsai.com/[tool-slug]/`, an indexable useful landing page only after launch approval, title and meta description, subdomain sitemap, and links to verified relevant published Guilds AI articles and reverse links where helpful. The main website may link to the directory through navigation or a /free-tools/ gateway without duplicating the individual tool pages. Avoid duplicate search intent, premature indexing, and thin pages. Keep the existing site structure and publication workflows intact. Changes to live WordPress, navigation, sitemap or cross-links require explicit authorization.

O01: Monitor actual cost boundaries, dependencies, usability and defects. If limits or terms change, disable affected functionality or replace it with a free alternative. Do not initiate paid usage or promise background monitoring. Record verified progress and next actions in the project repository.

## Completion and owner report

Report functional scope, actual test evidence, dependency licenses, incremental cost estimate and assumptions, provider limitations, privacy model, related content pillar, proposed URL, and any unresolved checks. No public launch or claim of guaranteed unlimited free operation without evidence.
