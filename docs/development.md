# Mabar Control Chrome: development setup (from source)

For developers who have the Mabar Desktop and Mabar Extension sources (maintainer access). This is how to use Mabar Control Chrome now, before a released installer and a current Chrome Web Store build exist. The Web Store copy of the extension is older and has no browser control; publishing a new one comes later.

**Verified** on Linux on 2026-12-27 (Node.js 22, Python 3.11, a Chrome for Testing profile made for the test): the extension paired by itself in a few seconds, then open page, read, click, screenshot and close tab all passed. **Not verified:** macOS. **Not supported:** Windows from source; use a packaged Desktop build there.

You do not need to open Mabar Desktop for the `browser_*` tools. The first tool call starts a small local runtime from the Desktop sources.

## 1. Sources

- A current Mabar Desktop checkout with its Node packages installed (`npm ci`).
- A current Mabar Extension checkout.

Below, `<desktop>` and `<extension>` are the absolute paths of those checkouts.

## 2. CLI in its own environment

```sh
python3 -m venv "$HOME/.venvs/mabar-agent"
"$HOME/.venvs/mabar-agent/bin/pip" install -e <desktop>/agent-harness
"$HOME/.venvs/mabar-agent/bin/mabar-agent" mcp serve --help
```

An older Mabar CLI may already be on your PATH and has no `mcp` command, so register the full path as below.

## 3. Load the extension

In the Chrome profile you want to control:

1. Open `chrome://extensions` and turn on **Developer mode**.
2. **Load unpacked** and choose `<extension>/flow-key-grabber`.
3. Turn off any Web Store copy of **Flow Pro Master Tool** in that profile.
4. Copy the **ID** of the unpacked extension (32 letters).

The ID depends on the folder path: it is the same in every profile that loads the same folder, and it changes if the folder moves.

## 4. Register the tools for your agent

Only with your permission. Replace `<extension-id>` with the ID from step 3. If `mabar-browser` is already registered, remove it first (`claude mcp remove mabar-browser` or `codex mcp remove mabar-browser`).

Claude Code:

```sh
claude mcp add --scope user mabar-browser -e MABAR_NATIVE_MESSAGING_DEV_EXTENSION_IDS=<extension-id> -- "$HOME/.venvs/mabar-agent/bin/mabar-agent" mcp serve
```

Codex:

```sh
codex mcp add mabar-browser --env MABAR_NATIVE_MESSAGING_DEV_EXTENSION_IDS=<extension-id> -- "$HOME/.venvs/mabar-agent/bin/mabar-agent" mcp serve
```

Then start a new agent session.

## 5. Check

Ask the agent to call `browser_tabs`: your profile should show as connected within a few seconds. Then ask it to open `https://example.com` and close that tab.

## If it does not connect

The log is `~/.config/MabarBrowserControl/runtime.log` on Linux.

| What you see | What to do |
| --- | --- |
| `browser_tabs` lists no profile | Check that the registered ID is the ID shown in `chrome://extensions`. A runtime that was already running keeps the old ID: stop it with `node <desktop>/electron/flow/browser_runtime_main.cjs stop` and call the tool again. |
| The log says `Native Messaging dipakai folder lain` | Another Mabar data folder owns the Chrome connection file. In a terminal run `node <desktop>/electron/flow/browser_runtime_main.cjs native claim`, with the same `MABAR_NATIVE_MESSAGING_DEV_EXTENSION_IDS` set, and confirm. |
| `BROKER_UNAVAILABLE` | Read the log. Check that `node` on the agent's PATH is a current Node.js (or set `MABAR_NODE_EXECUTABLE`), and that `npm ci` was run in `<desktop>`. |

## Flow and account commands

`mabar-agent accounts ...` and `mabar-agent flow ...` need Mabar Desktop itself; the small runtime only offers browser tools. Start Desktop from source (see its own developer guide) with the same `MABAR_NATIVE_MESSAGING_DEV_EXTENSION_IDS`. While Desktop runs, the browser tools use it too.
