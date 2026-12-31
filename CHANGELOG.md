# Changelog

## Unreleased

- The `video` skill follows the four goals the owner decided on 2026-12-31: `research`, `replicate`, `create` and `edit`. Adapting is replicating with the replaced parts listed in the brief; recommending, reviewing, repairing and delivering are steps inside those routes; publishing waits until upload is wired. There is no budget and no locked scope.
- Use an existing asset (the product's own photo, a clip, a video from elsewhere) as a shot when it meets the purpose; it is recorded with its checksum and never sent to Flow. `edit` works on a video from elsewhere.
- Omni Flash with a reference video (path 2) is test first; until it passes a real test, replicate with a start frame (path 1) or R2V (path 3).
- One Flow project serves one video (`video` and `flow` skills).
- The `product` skill matches the product data the owner decided on 2026-12-31: name, SKU, description and a category from a fixed list. There is no size field any more; the size is seen in the main photo and is never estimated.

## 0.4.0

- A Flow Character is created in the Flow page through Chrome, not over RPC. `mabar-agent flow character build` is switched off and refuses: the owner decided on 2026-12-31 that Characters are not created over RPC yet. The `flow` skill now says so in both places that used to send agents to the command, and drops `character binding verify`, which the CLI no longer has.

## 0.3.0

- The browser skill is named `control-chrome`, after Mabar Control Chrome. Its tab rules are part of it; a current Mabar runtime also sends a short version of them when the MCP server connects, so they apply without the plugin.

## 0.2.0

- **Renamed, one skill per job, English names.** `tutup-tab-browser` is now `browser` and covers every browser tool. The reference files of the `mabar` skill became the skills `research`, `product`, `flow`, `video` and `edit`. Update or reinstall the plugin to get them.
- Document how to install REA Video (from source, pinned; the PyPI package of the same name is unrelated) and how an agent breaks a video down and reviews it without any AI API key.
- Add `references/flow.md`: Google Flow is only a generation tool; CLI first, Mabar Control Chrome on the target account's profile as the fallback, no credit limit, moving to another connected account when credits run out while keeping Characters, references and script consistent, and how to create Flow Characters. Update `generation.md`, `browser.md`, `tutup-tab-browser` and the main skill to match.
- Align opt-in MCP examples and setup guidance with the development stdio launch command.
- Distinguish CLI presence from runtime, MCP, broker, profile and browser readiness; no automatic registration or new runtime bundled.
- Add package and diagnostic tests. Released runtime compatibility remains unverified.

## 0.1.0 — Integration preview

Shared skill, two marketplace manifests, read-only prerequisite diagnostic, documented runtime contract and opt-in MCP example. No verified runtime integration yet.
