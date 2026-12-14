# Agent installation and maintenance

Read README.md and docs/setup.md first. Use the current user's local agent and official plugin manager. Never assume an installed binary implements a proposed command. Use read-only help/version checks before invoking runtime features. Do not install other agents unless requested. Do not overwrite existing user configuration or enable unrestricted permissions. No unofficial runtime downloads. Missing runtime, authentication, extension or MCP capability is a blocker to report, not something to fabricate. Do not ask the user to paste passwords or cookies.

For maintainers: preserve a single skill tree and two thin manifests. Run `python3 -m unittest discover -s tests` before publishing. Keep private code and data out of this repository. No runtime support claim until integration tests pass. Do not publish on behalf of a user without their authorization.
