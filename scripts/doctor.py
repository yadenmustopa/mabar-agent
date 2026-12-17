"""Read-only prerequisite discovery; never launches binaries or reads credentials."""
import json
import platform
import shutil


def report():
    paths = {name: shutil.which(name) for name in ("mabar-agent", "mabar", "claude", "codex")}
    blockers = []
    if not paths["mabar-agent"]:
        blockers.append("Mabar CLI (mabar-agent) not on PATH; locate the trusted installed executable or obtain the official installer from the maintainer.")
    if paths["mabar"] and not paths["mabar-agent"]:
        blockers.append("A different mabar executable is present; its compatibility with the development MCP command is not established.")
    if not (paths["claude"] or paths["codex"]):
        blockers.append("No target agent CLI on PATH; desktop-only clients may still exist.")
    # PATH presence is not runtime or browser readiness. A real host must verify
    # the installed executable, MCP tools, broker, profile and browser behavior.
    return {
        "os": platform.system(),
        "architecture": platform.machine(),
        "detected": {key: bool(value) for key, value in paths.items()},
        "runtime_verified": False,
        "mcp_verified": False,
        "checks": {
            "mabar_cli_on_path": "found" if paths["mabar-agent"] else "not_found",
            "runtime_compatibility": "not_run",
            "mcp_handshake": "not_run",
            "desktop_broker": "not_run",
            "extension_pairing": "not_run",
            "browser_actions": "not_run",
            "flow_capabilities": "not_run",
        },
        "status": "prerequisites_only",
        "blockers": blockers,
    }


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))
