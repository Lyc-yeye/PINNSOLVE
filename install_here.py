"""Select and verify the local PINOsolve wheel. Run in an activated venv."""
import hashlib
import platform
from pathlib import Path
import subprocess
import sys
import sysconfig


def target():
    if sys.implementation.name != "cpython" or sys.version_info < (3, 11) or sys.maxsize < 2**32:
        raise SystemExit("Use 64-bit CPython 3.11 or newer.")
    if sysconfig.get_config_var("Py_GIL_DISABLED"):
        raise SystemExit("Use standard CPython with the GIL (abi3).")
    machine = platform.machine().lower()
    cpu = {"amd64": "x86_64", "arm64": "aarch64"}.get(machine, machine)
    if sys.platform == "win32" and sysconfig.get_platform() == "win-amd64":
        return "win_amd64"
    if sys.platform == "linux" and cpu == "x86_64":
        return "manylinux_2_17_" + cpu
    if sys.platform == "darwin" and cpu == "aarch64":
        return "macosx_11_0_arm64"
    raise SystemExit(f"No compatible build for {sys.platform}/{machine}.")


def main():
    folder = Path(__file__).resolve().parent / "downloads"
    wheel = folder / ("pinosolve-0.3.0a2-cp311-abi3-" + target() + ".whl")
    sums = {name: digest for digest, name in (line.split() for line in
            (folder / "SHA256SUMS.txt").read_text(encoding="utf8").splitlines())}
    if hashlib.sha256(wheel.read_bytes()).hexdigest() != sums.get(wheel.name):
        raise SystemExit("SHA-256 mismatch. Download a fresh copy.")
    print(wheel.name, flush=True)
    subprocess.run([sys.executable, "-m", "pip", "install", str(wheel)], check=True)


if __name__ == "__main__":
    main()
