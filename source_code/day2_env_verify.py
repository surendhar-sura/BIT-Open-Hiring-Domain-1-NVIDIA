"""Day 2: Environment verification script for Domain 1 (NVIDIA).

Checks Python interpreter version, pip, Python 3 availability, Jupyter
availability, Git CLI version/config, and VS Code CLI genuinely on the host.
"""

from __future__ import print_function

import datetime
import json
import os
import platform
import subprocess
import sys


def run_probe(cmd):
    """Run a shell-safe command probe and return (found, exit_code, output)."""
    try:
        proc = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        out, err = proc.communicate()
        combined = (out or b"") + (b"\n" + err if err else b"")
        text = combined.decode("utf-8", "replace").strip()
        # Filter Windows Store alias false-positive message for python3
        if "Microsoft Store" in text or "was not found" in text:
            return False, proc.returncode, text
        return proc.returncode == 0, proc.returncode, text
    except OSError as exc:
        return False, -1, str(exc)


def main():
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    py_ver = sys.version.split()[0]
    py_major = sys.version_info[0]

    py3_ok, py3_rc, py3_out = run_probe(["cmd", "/c", "python3 --version"])
    jup_ok, jup_rc, jup_out = run_probe(["cmd", "/c", "jupyter --version"])
    git_ok, git_rc, git_out = run_probe(["git", "--version"])
    git_user_ok, _, git_user = run_probe(["git", "config", "user.name"])
    git_mail_ok, _, git_mail = run_probe(["git", "config", "user.email"])
    pip_ok, _, pip_out = run_probe([sys.executable, "-m", "pip", "--version"])
    code_ok, _, code_out = run_probe(["cmd", "/c", "code --version"])

    results = {
        "timestamp": timestamp,
        "os": platform.platform(),
        "active_python": {
            "executable": sys.executable,
            "version": py_ver,
            "major_version": py_major,
            "python3_compliant": py_major >= 3,
        },
        "checks": [
            {
                "tool": "Python (Active PATH)",
                "status": "INSTALLED_LEGACY" if py_major < 3 else "VERIFIED",
                "detail": "Python " + py_ver + " at " + sys.executable,
            },
            {
                "tool": "Python 3.x (python3)",
                "status": "VERIFIED" if py3_ok else "PENDING_INSTALL",
                "detail": py3_out if py3_out else "Not installed (Windows Store alias stub)",
            },
            {
                "tool": "pip Package Manager",
                "status": "VERIFIED" if pip_ok else "MISSING",
                "detail": pip_out,
            },
            {
                "tool": "Jupyter Notebook",
                "status": "VERIFIED" if jup_ok else "PENDING_INSTALL",
                "detail": jup_out if jup_out else "Not installed on system",
            },
            {
                "tool": "Git CLI",
                "status": "VERIFIED" if git_ok else "MISSING",
                "detail": git_out + (" | user=" + git_user if git_user_ok else ""),
            },
            {
                "tool": "VS Code IDE",
                "status": "VERIFIED" if code_ok else "NOT_ON_PATH",
                "detail": " | ".join(code_out.splitlines()) if code_ok else code_out,
            },
        ],
    }

    print("=== DOMAIN 1 (NVIDIA) - DAY 2 ENVIRONMENT AUDIT ===")
    print("Timestamp   :", timestamp)
    print("Host OS     :", results["os"])
    print("Active Py   :", sys.executable, "->", py_ver)
    print("-" * 55)
    for item in results["checks"]:
        print("[{0:16s}] {1}: {2}".format(item["status"], item["tool"], item["detail"]))

    evidence_dir = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "evidence"
    )
    if os.path.isdir(evidence_dir):
        out_json = os.path.join(evidence_dir, "env_verification_result.json")
        with open(out_json, "w") as f:
            json.dump(results, f, indent=2)
        print("-" * 55)
        print("Saved structured audit JSON to:", out_json)


if __name__ == "__main__":
    main()
