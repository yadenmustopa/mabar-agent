# Changelog

## Unreleased

- Document how to install REA Video (from source, pinned; the PyPI package of the same name is unrelated) and how an agent breaks a video down and reviews it without any AI API key.
- Add `references/flow.md`: Google Flow is only a generation tool; CLI first, Mabar Control Chrome on the target account's profile as the fallback, no credit limit, moving to another connected account when credits run out while keeping Characters, references and script consistent, and how to create Flow Characters. Update `generation.md`, `browser.md`, `tutup-tab-browser` and the main skill to match.
- Align opt-in MCP examples and setup guidance with the development stdio launch command.
- Distinguish CLI presence from runtime, MCP, broker, profile and browser readiness; no automatic registration or new runtime bundled.
- Add package and diagnostic tests. Released runtime compatibility remains unverified.

## 0.1.0 — Integration preview

Shared skill, two marketplace manifests, read-only prerequisite diagnostic, documented runtime contract and opt-in MCP example. No verified runtime integration yet.
