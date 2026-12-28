---
name: mabar
description: Use Mabar for video research, video understanding, reference replication, data-driven video creation, generation, editing, rendering or authorized Chrome control.
---
# Mabar

Use the installed Mabar runtime as the authority for capabilities. Verify the trusted installed CLI and check its help before calling unfamiliar commands. Use the CLI for Mabar operations. For authorized browser work, verify the local browser MCP entry point `mabar-agent mcp serve` before use. Proposed commands are not implemented merely because this skill describes them. If missing, report the blocker; do not independently install engines or bypass Mabar.

Route by user goal and load only the relevant reference:
- Research or winning recommendations: references/research.md.
- Analyze or replicate a supplied video: references/understand.md and references/production.md.
- Create or adapt: references/production.md; research only as needed.
- Edit or render: references/editing.md.
- Generate media: references/generation.md. Google Flow (generation, Characters, switching accounts): references/flow.md.
- Browser interaction: references/browser.md.

Product data: never assume a product's size (`dimension`). Fill it only from what the user says or from a source you can show (label, packaging, official product page), and tell the user which. Do not estimate it from a photo, a category or a similar product. If there is no such source, leave it empty and ask.

Product photos are stored once. Never ask the user again for a photo Mabar already has: `mabar-agent --json product-reference photos <id>` saves them as local files (main photo and multi-view sheet) to use as references. The generation prompt is written at generation time; it is not stored on the product.

Uploading a local file: Mabar only reads from its own folders, listed by `mabar-agent --json schema` (`data.workspace_roots`). Copy a file from elsewhere into a subfolder of the user's result folder (not the app data folder) and upload the copy; `PATH_OUTSIDE_WORKSPACE` means it is still outside. If no result folder is listed, ask the user to choose one in Mabar.

System first: use deterministic tools for measurements, filtering, job execution, polling, validation and storage. Agent handles interpretation, creative decisions and unresolved exceptions. Use compact results and retrieve evidence selectively. Never hide errors. Preserve project state, explicit user goal, provenance and permissions. Do not publish unless the user explicitly asked for it. Mabar does not limit credits; managing Flow accounts is your job (references/flow.md). CAPTCHA/MFA requires manual user action. Never expose credentials.
