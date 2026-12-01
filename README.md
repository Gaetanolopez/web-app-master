# Web App Master — MVP-first reusable development pipeline

Duplicate this private template for each app. Give ChatGPT the project repository URL and `Initialise Web App: [idea]`, then `Continue` to advance the next ready tasks. The default is to build and functionally test a private, zero-spend MVP using synthetic data, then ask whether it is worth preparing for launch. Routine development does not require repeated owner approvals.

Read [MASTER.md](MASTER.md), [AGENTS.md](AGENTS.md), [config.json](config.json), [roadmap.json](roadmap.json) and [progress.json](progress.json). GitHub remains the source of truth. Essential protections, existing repository rules, explicit production preparation and public launch approvals remain in force. Existing projects copied from earlier versions need a deliberate workflow migration.

## Guilds AI Free Apps (optional)

For a permanently free Guilds AI app, duplicate this template into a private project repository, then use `Initialise Guilds AI Free App: [idea]`. The [free-app profile](GUILDS_FREE_APPS.md) sets zero incremental cost, no monetisation, browser-first design and content-pillar integration. `Continue` automatically reapplies the saved product mode. Standard commercial projects keep their existing workflow.

## Optional starter and checks

Run `python3 -m http.server 8000 --bind 127.0.0.1 --directory starter` and open http://127.0.0.1:8000 for a local UI shell. Run `python3 scripts/validate.py` and `python3 -m unittest discover -s tests` to validate the template. These commands do not deploy or purchase services.
