# Setup (integration preview)

One public integration package, one locally installed Mabar runtime. The plugin supplies shared agent instructions; the runtime supplies CLI and MCP; the existing Mabar extension supplies browser execution. No second MCP runtime or extension is bundled here.

For the short, per-agent version of this guide for Mabar Control Chrome (skill, MCP tools and extension), see the "Mabar Control Chrome" section of the [README](../README.md).

## 1. Prerequisites

- Use a local MCP-capable agent on the machine running Mabar Desktop. Cloud-only sessions cannot reach a local desktop without a supported, explicitly authorized local connection.
- Run `python3 scripts/doctor.py` (Windows: `py -3 scripts/doctor.py`) from this repository. It checks PATH only, never executes binaries or reads credentials. Desktop clients may be installed even if their CLI is absent.
- Obtain Mabar Desktop and its CLI only from the maintainer's verified distribution. This preview has no verified official installer URL. If missing, report the blocker; do not download substitute binaries or independently install upstream engines.
- Start Mabar Desktop, complete required account authentication in its own UI, install the existing official Mabar Flow Extension and complete its supported local pairing. Do not request passwords, cookies or verification codes in agent chat. Login to a target website remains subject to that website's requirements.

## 2. Install the plugin

Follow [README](../README.md) using the existing agent's official plugin manager. Check existing marketplace entries first. Do not edit unrelated settings or change approval defaults.

Plugin installation is independent of MCP registration. Installing the plugin does not register or enable browser control and does not prove the runtime is working.

Installing the plugin also installs its skills, including `tutup-tab-browser`, which tells the agent to remember the browser tabs it opens and to close each one when it is no longer needed. After installing, check that the host lists the `tutup-tab-browser` skill (Claude Code: the `/skills` view of the session; Codex: the plugin's skill list) and report PASS, FAIL or NOT_RUN. The skill is instructions only: it does not register MCP or enable browser control.

## 3. Register the local MCP (opt-in development configuration)

The current development launch interface is:

```sh
mabar-agent mcp serve
```

This is a local stdio process, not a remote service. The example does not establish that any released installer supports it. There is no verified release version or cross-platform installation proof yet.

Before registration, confirm the executable is the trusted installed Mabar CLI and verify `mabar-agent --help` and `mabar-agent mcp serve --help` on that executable without starting a server. If the command is missing or incompatible, stop and report the blocker. Resolve the actual absolute executable path; use that path in the examples if the agent does not inherit the terminal's PATH. Do not substitute a similarly named executable or an unofficial download.

Only register after the user explicitly authorizes browser access. Check the current MCP configuration for an existing Mabar service, including under a different name. Keep one registration per host configuration; do not enable manual and plugin-bundled entries together. Never overwrite unrelated entries. Use the narrowest supported configuration scope the user approves.

### Codex

Use Settings → MCP servers → Add server (STDIO) in the local Desktop client, specifying name `mabar-browser`, the verified command and arguments `mcp`, `serve`. Alternatively, in a compatible local Codex CLI:

```sh
codex mcp list
codex mcp add mabar-browser -- mabar-agent mcp serve
```

Manual TOML alternative: merge only the entry from [examples/codex-mcp.toml](../examples/codex-mcp.toml) into the applicable host configuration, not the whole file. Choose one method. See the [official Codex MCP guide](https://developers.openai.com/codex/mcp/).

### Claude Code

After checking the chosen scope and existing registrations:

```sh
claude mcp list
claude mcp add --transport stdio mabar-browser -- mabar-agent mcp serve
```

Use the host's supported scope option when explicitly requested. See the [official Claude Code MCP guide](https://code.claude.com/docs/en/mcp).

### Claude Desktop and other compatible local MCP clients

Merge the single `mabar-browser` entry from [examples/mcp.json](../examples/mcp.json) into the client's MCP server configuration, using the actual trusted CLI path. Preserve all other entries. Use the client's official setup and restart/reload procedure; do not assume every host or OS supports the same configuration.

## 4. Verify, do not assume

Report each check as PASS, FAIL or NOT_RUN with a short reason.

| Check | Required evidence |
| --- | --- |
| Plugin discovery | Host lists the requested Mabar plugin, and its `mabar` and `tutup-tab-browser` skills, where supported |
| CLI/runtime | Trusted installed CLI reports help/version and an independently verified compatible runtime |
| MCP discovery | Host initializes the local server and lists actual tools |
| Broker | A documented read-only MCP status operation reaches the local Desktop |
| Extension/profile | Status confirms an authorized connected profile; omit account identifiers from shared logs |
| Browser | An authorized harmless read-only browser operation (for example `browser_tabs`, then a snapshot of a tab you opened) returns its result; a connection or a tab list alone is not proof of interactive control |
| Production | Separate authorized workflow evidence; never spend generation credits for setup diagnostics |

If an advertised tool is absent or an operation cannot be verified, mark that capability unavailable or NOT_RUN. Do not claim readiness from plugin installation, PATH detection, a successful handshake, or planned tool names alone. General browser-control capability, simultaneous sessions, and existing Flow non-regression require separate acceptance.

## 5. Updates and removal

Use the official agent plugin manager and Mabar updater separately. Do not auto-upgrade managed video dependencies or enable browser control automatically. To remove the integration, remove only the confirmed Mabar plugin and its specific MCP entry using the host's supported controls. Preserve user projects, credentials and unrelated settings.
