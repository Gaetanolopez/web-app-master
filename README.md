# Web App Master — reusable development pipeline

This repository is a template, not a finished commercial product. Duplicate it into a private repository for each project. Keep the original template intact. Give ChatGPT the project repository URL and one command. First: `Initialise Web App: [idea]`. Then `Continue` in the same dedicated workflow chat, or use an explicit command from MASTER.md in a new chat.

Read [MASTER.md](MASTER.md), [AGENTS.md](AGENTS.md), [config.json](config.json), [roadmap.json](roadmap.json) and [progress.json](progress.json). GitHub is the source of truth. Use Issues for detailed tasks and PRs for changes; do not store credentials here.

## Run the optional starter

From the repository root, run `python3 -m http.server 8000 --bind 127.0.0.1 --directory starter` and open http://127.0.0.1:8000. This dependency-free demo is a local UI shell only; choose the actual stack after product and architecture decisions. Run `python3 scripts/validate.py` and `python3 -m unittest discover -s tests` to check the workflow data and starter. No deployment or service purchase is performed by these commands.
