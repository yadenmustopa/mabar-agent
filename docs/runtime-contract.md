# Runtime contract — development preview, not implemented by this repository

The private Desktop + Backend repository owns runtime, CLI, job runner, API, registry, authentication and local MCP bridge. The existing private Extension repository owns browser interaction. No extra private repository or fork is required until an integration test proves it necessary.

| Capability | Expected owner | Release gate |
| --- | --- | --- |
| CLI discovery, auth and compact output | Desktop | Verify actual command names and schema |
| REA Video and HyperFrames | Desktop | Pin tested versions; local smoke tests |
| Generation and account history | Desktop | Reconcile timeout; authorized cross-account asset portability |
| Local MCP stdio | Desktop | Handshake, authenticated local IPC, per-session authorization |
| Browser control (connects the agent to Chrome) | Desktop + Extension | Parallel Claude/Codex sessions act on tabs they name without interfering; tabs can be listed, opened and closed; the agent, guided by the `tutup-tab-browser` skill, closes the tabs it no longer needs |
| Native upload/download | Desktop + Extension | No crossed files; serialize foreground operations |
| Human verification | Desktop | Pause affected resource and resume safely |
| Registry and research | Backend | Evidence, metric provenance and access control |

The development launch contract for local MCP is `mabar-agent mcp serve` (stdio). It is not a verified released runtime interface. The command is documented for opt-in compatibility testing only; see [setup](setup.md) and the examples. Discover all other commands and tools from the actual trusted installed CLI and MCP host. A listing or handshake alone does not imply browser action, provider or production support. Use summary/detail/raw responses, with stable IDs and evidence retrieval, preserve errors and exit codes. Track byte reduction separately from measured LLM token usage. No global command interception or provider proxy.

Release gates: test clean install on supported OS; confirm official signed download manifest and checksums; test both agent versions, plugin upgrade, uninstall, authentication, MCP and concurrent sessions. Prove replicate flow from reference to rendered output and verify no duplicate spend. No automatic MCP registration in this preview. Activate bundled MCP only after supported host packaging, compatible runtime, same-profile and cross-profile session isolation, and existing Flow non-regression have been verified. Antigravity and other agents are future scope. Do not claim production readiness until gates pass.
