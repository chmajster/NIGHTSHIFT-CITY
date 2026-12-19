"""Build or launch the Win64 project with the installed Unreal Engine."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import winreg

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "NightshiftCity.uproject"


def find_engine():
    root = os.getenv("UE_ROOT")
    version = json.loads(PROJECT.read_text(encoding="utf-8-sig"))["EngineAssociation"]
    if not root:
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Epic Games\Unreal Engine\Builds") as key:
                root = winreg.QueryValueEx(key, version)[0]
        except OSError:
            sys.exit(f"Set UE_ROOT to the Unreal {version} installation directory.")
    engine = Path(root).resolve() / "Engine"
    metadata = engine / "Build/Build.version"
    if not metadata.is_file():
        sys.exit(f"Missing {metadata}. Check UE_ROOT.")
    info = json.loads(metadata.read_text(encoding="utf-8-sig"))
    if f"{info['MajorVersion']}.{info['MinorVersion']}" != version:
        sys.exit(f"Expected Unreal {version}. Check UE_ROOT.")
    return engine


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["editor", "game", "smoke", "play"])
    action = parser.parse_args().action
    engine = find_engine()
    temp = ROOT / "Saved/BuildTemp"
    temp.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, TEMP=str(temp), TMP=str(temp))
    if action in ("editor", "game"):
        target = PROJECT.stem + ("Editor" if action == "editor" else "")
        cmd = [engine / "Build/BatchFiles/Build.bat", target, "Win64", "Development",
               f"-Project={PROJECT}", "-WaitMutex", "-NoUBA"]
    else:
        cmd = [engine / "Binaries/Win64/UnrealEditor-Cmd.exe", PROJECT, "-game", "-NoSplash"]
    if not cmd[0].is_file():
        sys.exit(f"Missing {cmd[0]}")
    if action == "smoke":
        log = ROOT / "Saved/Logs/Smoke.log"
        log.parent.mkdir(parents=True, exist_ok=True)
        log.unlink(missing_ok=True)
        cmd.extend(["-Unattended", "-NullRHI", "-NoSound", "-NoP4",
                    "-ExecCmds=quit", "-DDC=NoZenLocalFallback", f"-abslog={log}"])
    result = subprocess.run(cmd, cwd=ROOT, env=env, timeout=300 if action == "smoke" else None)
    if action == "smoke":
        output = log.read_text(encoding="utf-8", errors="replace") if log.exists() else ""
        if result.returncode or "Bringing World" not in output or ": Error:" in output:
            sys.exit(f"Smoke failed (exit {result.returncode}). Inspect {log}")
        print(next(line for line in output.splitlines() if "Bringing World" in line))
    return result.returncode


if __name__ == "__main__":
    sys.exit(main())
