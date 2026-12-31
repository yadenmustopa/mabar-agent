# Mabar Agent

Agent integration for Mabar: video research, reference replication, data-driven production, editing and rendering. The same skills for Claude Code and Codex; other agents may be supported later.

**Status: integration preview (0.4.0), not a working standalone video engine.** Mabar Desktop/CLI and browser extension are separate, privately maintained products. The development MCP launch contract is documented, but installation, browser actions and concurrent agent sessions are not yet verified against a released runtime. No official runtime download URL has been supplied yet. This package does not download executables or enable browser control automatically.

## Install with an AI agent

Give your local agent https://github.com/yadenmustopa/mabar-agent and say:

> Install the Mabar plugin from this repository for my current agent. Read AGENTS.md and docs/setup.md, verify prerequisites, and report capabilities separately. Register the local MCP only with my explicit permission and a compatible, trusted Mabar runtime. Do not invent commands, download unofficial binaries or change security settings.

## Install Mabar Control Chrome with an AI agent

Give your local agent https://github.com/yadenmustopa/mabar-agent and say:

> Set up Mabar Control Chrome for my current agent. Read README.md (section "Mabar Control Chrome"), AGENTS.md and docs/setup.md. Install the Mabar skills the way my agent supports. Register the local MCP server `mabar-browser` (`mabar-agent mcp serve`) only after I give permission and only after verifying the trusted installed Mabar CLI. Tell me which Chrome profile still needs the Mabar extension. Check with `browser_tabs`, report PASS/FAIL/NOT_RUN for each step, and do not invent commands, download unofficial binaries or change security settings.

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

Run `python3 scripts/doctor.py` (Windows: `py -3 scripts/doctor.py`) from this repository to inspect local prerequisites. It does not launch any executable, install, authenticate or verify the runtime. Follow [setup](docs/setup.md) for the opt-in MCP setup for Codex, Claude Code and Claude Desktop. The development launch command is `mabar-agent mcp serve` (stdio); verify it on the installed runtime before registering it. The plugin does not register MCP automatically. Plugin installation, MCP discovery, and browser readiness are separate checks.

## Skills

One skill per job. In Claude Code they appear as `/mabar:<name>`; an agent also loads them by itself when the request matches.

| Skill | For |
| --- | --- |
| `mabar` | entry point and shared rules |
| `control-chrome` | Mabar Control Chrome: open, read, screenshot, click, type, scroll, upload, check downloads, close tabs |
| `research` | research, and analyze a supplied video |
| `product` | stored product data and photos |
| `flow` | generate images and videos with Google Flow, Characters, accounts |
| `video` | plan and make a video (replicate, adapt, create) |
| `edit` | edit and render with HyperFrames |

## Mabar Control Chrome (browser control for any agent)

Mabar Control Chrome connects your agent to your own Chrome: it lists your Chrome profiles and tabs, opens a page as a new tab, acts on the tab the agent names (read, screenshot, click, type, press a key, scroll, upload a file) and closes a tab when asked. It only connects; it does not own or lock tabs and it does not refuse an action because of what is on the page. **The agent decides which tab to touch and when to close it.** That is what the `control-chrome` skill in this repository teaches every agent: remember the tabs you open, act only on your own tabs, close each one when it is no longer needed, never close a Flow tab that is making a video, and ask the user before a password, a payment, a deletion or anything that cannot be undone.

Developing from source (the released installer and a current Web Store build do not exist yet)? Follow [development setup](docs/development.md), verified on Linux.

It has three parts, and all three are needed:

| Part | What it is | Where it comes from |
| --- | --- | --- |
| Skills | the instructions above (the `control-chrome` skill, plus the other Mabar skills) | this repository, installed as the `mabar` plugin |
| Tools (MCP) | `mabar-agent mcp serve`, a local stdio server with 15 `browser_*` tools | the installed Mabar runtime (not bundled here) |
| Chrome extension | the Mabar extension, loaded in each Chrome profile you want to control | the Mabar distribution (not bundled here) |

### 1. Install the skills

- **Claude Code:** `claude plugin marketplace add yadenmustopa/mabar-agent`, then `claude plugin install mabar@mabar`.
- **Codex:** `codex plugin marketplace add yadenmustopa/mabar-agent`, then install **Mabar** from the marketplace picker.
- **Any other agent that reads `SKILL.md` skill folders:** copy the folders under `plugins/mabar/skills/` (at least `plugins/mabar/skills/control-chrome/` for browser control) into that agent's skills directory. Rename them with a `mabar-` prefix if the agent already has skills with those names.
- **An agent with no skill support:** paste the text of `plugins/mabar/skills/control-chrome/SKILL.md` into the agent's standing instructions (for example its project instructions file).

Check that the agent now lists the `control-chrome` skill. Installing the skills does not enable browser control by itself.

### 2. Register the tools (MCP), only with your permission

Every agent uses the same local stdio command, `mabar-agent mcp serve` (no port, no network). Verify it first on the trusted installed Mabar CLI, then register it once under the name `mabar-browser`:

- **Claude Code:** `claude mcp add --transport stdio mabar-browser -- mabar-agent mcp serve`
- **Codex:** `codex mcp add mabar-browser -- mabar-agent mcp serve`, or merge [examples/codex-mcp.toml](examples/codex-mcp.toml).
- **Claude Desktop, and any other MCP client that supports local stdio servers:** merge the single entry from [examples/mcp.json](examples/mcp.json) into the client's MCP server configuration (the file location and reload steps differ per client; follow that client's own documentation).

Details, scopes and the checks to run are in [docs/setup.md](docs/setup.md). Register one `mabar-browser` entry per agent; do not enable it twice.

### 3. Load the extension in the Chrome profile

Install the Mabar extension in each Chrome profile you want the agent to use and let it pair on its own with the Mabar runtime (no code to type). The agent chooses the profile by the account email shown by `browser_tabs`.

### 4. Check it works

Ask the agent to call `browser_tabs`. You should see your profile as connected, with its tabs. Then ask it to open a harmless page (for example `https://example.com`); it should appear as a new tab, without a new window and without changing the tab you are looking at, and it should close that tab when it is done. Report each check as PASS, FAIL or NOT_RUN; do not claim readiness from the install alone.

### The tools

`browser_tabs`, `browser_profiles`, `browser_open_profile`, `browser_open_page`, `browser_snapshot`, `browser_screenshot`, `browser_navigate`, `browser_click`, `browser_type`, `browser_key`, `browser_scroll`, `browser_upload`, `browser_stage_file`, `browser_verify_file`, `browser_close_tab`. Actions name their tab with `profile_id` and `tab_id`. A click, typing, key press or upload brings a hidden tab to the front of its own window first, because Chrome does not process input in hidden tabs.

## Architecture

Mabar CLI first; MCP for interactive browser control (it only connects the agent to Chrome; the agent decides which tab to use); shared skills for agent decisions, including `control-chrome`, which closes the tabs the agent no longer needs. Mabar owns assets, jobs, authentication, account selection and registry. REA Video and HyperFrames are managed dependencies of Mabar, not separately installed agent plugins. No global hooks, API proxy or separate AI orchestrator.

- [Runtime contract and release gates](docs/runtime-contract.md)
- [Upstream references](docs/upstream.md)
- [Security](SECURITY.md)

Public source here is integration material only. No private Mabar source, credentials, customer data or paid template assets belong here.
