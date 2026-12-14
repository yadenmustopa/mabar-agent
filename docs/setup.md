# Setup

1. Inspect OS, local agent version and whether `mabar` is on PATH. Run the read-only doctor script. Cloud-only agents cannot control a local desktop without an explicitly supported connection.
2. If Mabar is missing, stop runtime setup and request the official signed installer from the maintainer. No verified distribution endpoint exists in this preview. Do not substitute upstream engines for Mabar.
3. Install only the requested plugin using README instructions. Check existing marketplace entries first; avoid duplicate registrations. Preserve all unrelated settings.
4. Use Mabar's own login UI or a documented CLI login if available. User completes authentication and security verification.
5. MCP is intentionally not automatically enabled in the preview. `examples/mcp.json` is a proposed configuration, not a registered server. Only after the installed runtime documents `mabar mcp serve --stdio` and the user approves browser access, use the agent's official MCP registration mechanism. Do not enable both plugin-bundled and manual MCP entries for the same service.
6. Verify plugin discovery, a harmless CLI command, MCP handshake and a read-only browser operation on an authorized tab. Report each check separately. Do not spend generation credits for diagnostics.
7. If any check fails, report partial setup and the exact blocker. Do not claim ready.

Updates: use the official agent marketplace and Mabar updater separately; never auto-upgrade REA Video or HyperFrames from an agent. Uninstall only Mabar's own plugin/MCP registration, preserving projects and credentials unless explicitly requested.
