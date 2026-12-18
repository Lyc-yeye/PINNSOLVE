"""Run this file in the interpreter you use for your own programs."""
import sys
from pathlib import Path
import subprocess, hashlib, importlib.util, importlib.metadata, os, sysconfig

def main():
    here=Path(__file__).resolve().parent
    wheel=here/"pinnsolve-0.3.0a1-py3-none-win_amd64.whl"
    print("Python",sys.version.split()[0],sys.executable,flush=True)
    if sys.version_info[:2]<(3,11) or sysconfig.get_platform()!="win-amd64":
        raise SystemExit("Use 64-bit Windows Python 3.11 or newer.")
    if not wheel.is_file():
        raise SystemExit("Extract the entire archive into one directory first.")
    if hashlib.sha256(wheel.read_bytes()).hexdigest()!="ffc0d1214b63a2d959e2fe5d5c8e8ca910058e2a87e9c9c7d0b1765df2ae28f3":
        raise SystemExit("Wheel hash mismatch. Obtain a fresh copy from the author.")
    spec=importlib.util.find_spec("pinnsolve")
    if spec is not None:
        try:
            dist=importlib.metadata.distribution("pinnsolve")
            location=Path(dist.locate_file("pinnsolve/__init__.py")).resolve()
            ours=(location==Path(spec.origin).resolve() and (location.parent/"binaries.json").is_file()
                  and dist.version in ("0.2.0rc2","0.2.0rc3","0.2.0rc4","0.3.0a1","2.0.0") and dist.metadata.get("License")=="Proprietary")
        except (importlib.metadata.PackageNotFoundError,TypeError):
            ours=False
        if not ours:
            raise SystemExit("Another pinnsolve was found. No changes made. Check "+str(spec.origin))
    env=os.environ.copy()
    env.update(PIP_DISABLE_PIP_VERSION_CHECK="1",PIP_CONFIG_FILE=os.devnull)
    for k in ("PIP_PREFIX","PIP_TARGET","PIP_USER","PIP_REQUIRE_VIRTUALENV"):
        if env.get(k) and k in ("PIP_PREFIX","PIP_TARGET"):
            raise SystemExit("Unexpected pip destination. Check "+k)
    cmd=[sys.executable,"-B","-m","pip","install","--no-index","--no-deps","--no-compile","--force-reinstall","--no-cache-dir",str(wheel)]
    subprocess.run(cmd,check=True,env=env)
    subprocess.run([sys.executable,"-B","-P","-c","import pinnsolve as ps;print(ps.__file__);print(ps.check_installation(deep=True))"],check=True,env=env)
    print("Ready. Use import pinnsolve as ps in this Python. Restart any running notebook kernel.")

if __name__=="__main__":
    main()
