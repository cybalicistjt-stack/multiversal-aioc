"""Disposable hosted Windows runner only: actual silent NSIS install + uninstall."""
import json, os, pathlib, subprocess, sys, winreg
assert sys.platform=="win32" and os.environ.get("GITHUB_ACTIONS")=="true" and os.environ.get("RUNNER_ENVIRONMENT")=="github-hosted"
ROOT=pathlib.Path(os.environ["RUNNER_TEMP"])/"mbf-app05-install"
STATE=pathlib.Path(".installed-path.txt")
def call(*args):
    r=subprocess.run([str(a) for a in args],timeout=180)
    assert r.returncode==0, (args[0],r.returncode)
def install(folder):
    candidates=list(pathlib.Path(folder).glob("*.exe")); assert len(candidates)==1,candidates
    assert not ROOT.exists(),ROOT
    call(candidates[0].resolve(),"/S","/D="+str(ROOT))
    exe=ROOT/"multiversal-beyond-fortune.exe"
    assert exe.is_file(), list(ROOT.rglob("*"))
    assert list(ROOT.glob("uninstall*.exe")), "NSIS uninstaller missing"
    STATE.write_text(str(exe),encoding="utf-8")
    print(json.dumps({"installed_executable_bytes":exe.stat().st_size,"installed":True,"scope":"hosted CI per-user NSIS"}))
def uninstall():
    uninstaller=list(ROOT.glob("uninstall*.exe")); assert len(uninstaller)==1
    call(uninstaller[0],"/S")
    import time
    for _ in range(20):
        if not (ROOT/"multiversal-beyond-fortune.exe").exists():break
        time.sleep(.5)
    assert not (ROOT/"multiversal-beyond-fortune.exe").exists()
    print("PASS silent NSIS uninstall removes executable")
if sys.argv[1]=="install":install(sys.argv[2])
elif sys.argv[1]=="uninstall":uninstall()
else:raise SystemExit("unknown operation")
