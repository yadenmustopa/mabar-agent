---
name: mabar
description: Start here for any Mabar request that does not clearly belong to one of the other Mabar skills (control-chrome, research, product, flow, video, edit).
---
# Mabar

Use the installed Mabar runtime as the authority for capabilities. Verify the trusted installed CLI and check its help before calling unfamiliar commands. Use the CLI for Mabar operations. For authorized browser work, verify the local browser MCP entry point `mabar-agent mcp serve` before use. Proposed commands are not implemented merely because this skill describes them. If missing, report the blocker; do not independently install engines or bypass Mabar.

Load the skill that matches the user's goal:

| Skill | For |
| --- | --- |
| `control-chrome` | Control Chrome: open, read, click, type, upload, close tabs |
| `research` | Research, and analyze a supplied video |
| `product` | Stored product data and photos |
| `flow` | Generate images and videos, Characters, Flow accounts |
| `video` | Plan and make a video (replicate, adapt, create) |
| `edit` | Edit and render with HyperFrames |

System first: use deterministic tools for measurements, filtering, job execution, polling, validation and storage. Agent handles interpretation, creative decisions and unresolved exceptions. Use compact results and retrieve evidence selectively. Never hide errors. Preserve project state, explicit user goal, provenance and permissions. Do not publish unless the user explicitly asked for it. Mabar does not limit credits; managing Flow accounts is your job (`flow` skill). CAPTCHA/MFA requires manual user action. Never expose credentials.
