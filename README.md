# Mabar Agent

Agent integration for Mabar: video research, reference replication, data-driven production, editing and rendering. One shared skill for Claude Code and Codex; other agents may be supported later.

**Status: integration preview (0.1.0), not a working standalone video engine.** Mabar Desktop/CLI and browser extension are separate, privately maintained products. The future CLI/MCP contract is documented but not verified against a released runtime. No official runtime download URL has been supplied yet. This package does not download executables or enable browser control automatically.

## Install with an AI agent

Give your local agent https://github.com/yadenmustopa/mabar-agent and say:

> Install the Mabar plugin from this repository for my current agent. Read AGENTS.md and docs/setup.md, verify prerequisites, and report any blocked capabilities. Do not invent commands, download unofficial binaries or change security settings.

## Install manually (preview)

Claude Code:

```sh
claude plugin marketplace add yadenmustopa/mabar-agent
claude plugin install mabar@mabar
```

Codex:

```sh
codex plugin marketplace add yadenmustopa/mabar-agent
```

Then install Mabar from the marketplace picker in a supported Codex client. Check the installed version's help for CLI installation support. Restart or open a new session if required. For local testing replace the GitHub source with the absolute checkout path.

Run `python3 scripts/doctor.py` (Windows: `py -3 scripts/doctor.py`) from this repository to inspect local prerequisites. This does not install or authenticate anything. Follow [setup](docs/setup.md) for runtime and MCP activation. Plugin installation alone is not proof that video generation or browser control works.

## Architecture

Mabar CLI first; MCP for interactive browser control; shared skills for agent decisions. Mabar owns assets, jobs, authentication, account selection and registry. REA Video and HyperFrames are managed dependencies of Mabar, not separately installed agent plugins. No global hooks, API proxy or separate AI orchestrator.

- [Runtime contract and release gates](docs/runtime-contract.md)
- [Upstream references](docs/upstream.md)
- [Security](SECURITY.md)

Public source here is integration material only. No private Mabar source, credentials, customer data or paid template assets belong here.
