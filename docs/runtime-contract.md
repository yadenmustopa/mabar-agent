# Runtime contract — proposed, not implemented by this repository

The private Desktop + Backend repository owns runtime, CLI, job runner, API, registry, authentication and local MCP bridge. The existing private Extension repository owns browser interaction. No extra private repository or fork is required until an integration test proves it necessary.

| Capability | Expected owner | Release gate |
| --- | --- | --- |
| CLI discovery, auth and compact output | Desktop | Verify actual command names and schema |
| REA Video and HyperFrames | Desktop | Pin tested versions; local smoke tests |
| Generation and account history | Desktop | Reconcile timeout; authorized cross-account asset portability |
| Local MCP stdio | Desktop | Handshake, authenticated local IPC, per-session authorization |
| Shared browser pool | Desktop + Extension | Parallel Claude/Codex, safe lease release and reuse |
| Native upload/download | Desktop + Extension | No crossed files; serialize foreground operations |
| Human verification | Desktop | Pause affected resource and resume safely |
| Registry and research | Backend | Evidence, metric provenance and access control |

Candidate interface: `mabar doctor`, `mabar capabilities`, `mabar auth status`, `mabar mcp serve --stdio`. These are design targets only. Map to actual existing CLI before activating. Use summary/detail/raw responses, with stable IDs and evidence retrieval, preserve errors and exit codes. Track byte reduction separately from measured LLM token usage. No global command interception or provider proxy.

Release gates: test clean install on supported OS; confirm official signed download manifest and checksums; test both agent versions, plugin upgrade, uninstall, authentication, MCP and concurrent sessions. Prove replicate flow from reference to rendered output and verify no duplicate spend. Activate bundled MCP only after verified runtime support. Antigravity and other agents are future scope. Do not claim production readiness until gates pass.
