# Agent installation and maintenance

Read README.md and docs/setup.md first. Use the current user's local agent and official plugin manager. Never assume an installed binary implements a proposed command. Use read-only help/version checks before invoking runtime features. Do not install other agents unless requested. Do not overwrite existing user configuration or enable unrestricted permissions. No unofficial runtime downloads. Missing runtime, authentication, extension or MCP capability is a blocker to report, not something to fabricate. Do not ask the user to paste passwords or cookies.

For maintainers: preserve a single skill tree and two thin manifests. Run `python3 -m unittest discover -s tests` before publishing. Keep private code and data out of this repository. No runtime support claim until integration tests pass. Do not publish on behalf of a user without their authorization.

## Decisions backed by evidence

Within authorized task scope, agents may accept, merge, and close work when
valid sources and verification on the exact revision show the task goal and
acceptance criteria are met. Record the evidence and remaining limits.
A separate reviewer is optional when those conditions are met (owner decision,
2026-12-25). Check missing or conflicting evidence before claiming completion.
Branch protection and publishing authorization still apply.

Remove retired instructions and dependencies after checking consumers.
Keep one active source for each workflow and preserve the compatibility
required by verified installed runtimes.
