"""Read-only prerequisite discovery; never launches binaries or reads credentials."""
import json
import platform
import shutil


def report():
    paths = {name: shutil.which(name) for name in ("mabar", "claude", "codex")}
    blockers = []
    if not paths["mabar"]:
        blockers.append("Mabar runtime not on PATH; obtain official installer from maintainer.")
    if not (paths["claude"] or paths["codex"]):
        blockers.append("No target agent CLI on PATH; desktop-only clients may still exist.")
    return {"os": platform.system(), "architecture": platform.machine(),
            "detected": {key: bool(value) for key, value in paths.items()},
            "runtime_verified": False, "mcp_verified": False,
            "status": "prerequisites_only", "blockers": blockers}


if __name__ == "__main__":
    print(json.dumps(report(), indent=2))
