"""Release-shape APKs: audit with temporary CI-only signing; never distribute keys or APKs."""
import hashlib,json,os,pathlib,re,subprocess,sys,tempfile,time,zipfile,xml.etree.ElementTree as ET
PKG="com.newcaledoniagroup.multiversal.beyondfortune"
def run(*args,timeout=120):return subprocess.check_output([str(a) for a in args],text=True,stderr=subprocess.STDOUT,timeout=timeout).strip()
def sign_audit(root,sdk,out):
    assert os.environ.get("GITHUB_ACTIONS")=="true" and os.environ.get("RUNNER_ENVIRONMENT")=="github-hosted"
    root,sdk,out=map(pathlib.Path,(root,sdk,out)); signed=out/"signed"; signed.mkdir()
    tools=sorted([p for p in (sdk/"build-tools").iterdir() if all((p/x).exists() for x in ["apksigner","zipalign","aapt2"])],key=lambda p:tuple(int(x) for x in re.findall(r"\d+",p.name)),reverse=True)[0]
    found={}
    with tempfile.TemporaryDirectory(prefix="mbf-ci-key-") as d:
        key=pathlib.Path(d)/"ci-only.p12"
        # Non-secret throwaway credential, never upload or reuse for distribution.
        pw="temporary-mbf-ci-only"
        run("keytool","-genkeypair","-keystore",key,"-storetype","PKCS12","-storepass",pw,"-keypass",pw,"-alias","mbfci","-keyalg","RSA","-keysize","2048","-validity","2","-dname","CN=Disposable MBF CI proof","-noprompt")
        for apk in sorted(root.rglob("*.apk")):
            with zipfile.ZipFile(apk) as z:
                assert z.testzip() is None
                abis={x.split("/")[1] for x in z.namelist() if x.startswith("lib/") and x.endswith(".so")}
            if not abis:continue
            assert len(abis)==1,abis
            abi=next(iter(abis));assert abi in ("arm64-v8a","x86_64") and abi not in found
            aligned=pathlib.Path(d)/("aligned-"+abi+".apk")
            dest=signed/("mbf-"+abi+"-ci-release.apk")
            run(tools/"zipalign","-P","16","-f","4",apk,aligned)
            run(tools/"apksigner","sign","--ks",key,"--ks-key-alias","mbfci","--ks-pass","pass:"+pw,"--key-pass","pass:"+pw,"--out",dest,aligned)
            run(tools/"apksigner","verify","--verbose",dest)
            run(tools/"zipalign","-c","-P","16","4",dest)
            badging=run(tools/"aapt2","dump","badging",dest)
            assert f"package: name='{PKG}'" in badging,badging[:300]
            assert "application-debuggable" not in badging,"Release candidate debuggable"
            assert set(re.findall(r"^(?:minSdkVersion|sdkVersion):'(\d+)'\s*$",badging,re.M))=={"24"}
            assert "launchable-activity:" in badging
            perms=set()
            for line in (badging+"\n"+run(tools/"aapt2","dump","permissions",dest)).splitlines():
                if line.strip().startswith("uses-permission"):
                    m=re.match(r"uses-permission(?:-sdk-\d+)?:\s*(?:name=)?'([^']+)'",line.strip());assert m,line
                    perms.add(m.group(1))
            assert perms<={"android.permission.INTERNET",PKG+".DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION"},perms
            found[abi]={"filename":dest.name,"bytes":dest.stat().st_size,"sha256":hashlib.sha256(dest.read_bytes()).hexdigest(),"unsigned_build_bytes":apk.stat().st_size,"abi":abi,"permissions":sorted(perms),"debuggable":False,"min_sdk":24,"target_sdk":re.search(r"targetSdkVersion:'(\d+)'",badging).group(1),"signing":"ephemeral CI-only"}
            (out/("arm64-apk-path.txt" if abi=="arm64-v8a" else "emulator-apk-path.txt")).write_text(str(dest.resolve()))
    assert set(found)=={"arm64-v8a","x86_64"},found
    report=json.dumps(list(found.values()),indent=2);(out/"android-size.json").write_text(report+"\n");print(report);print("PASS non-debug release APK audit, signature, alignment and ABI split")
def adb(*args):return run("adb",*args,timeout=90)
def activity():
    a=adb("shell","cmd","package","resolve-activity","--brief",PKG).splitlines()[-1];assert a.startswith(PKG+"/"),a;return a
def nodes():
    adb("shell","uiautomator","dump","/sdcard/mbf-ci-ui.xml")
    return ET.fromstring(adb("shell","cat","/sdcard/mbf-ci-ui.xml"))
def labels(root):
    return [n.attrib.get("text","") or n.attrib.get("content-desc","") for n in root.iter("node") if n.attrib.get("package")==PKG]
def wait_ui(predicate,seconds=80):
    limit=time.monotonic()+seconds; last=[]
    while time.monotonic()<limit:
        try:
            root=nodes();last=labels(root)
            if predicate(root,last):return root
        except (subprocess.CalledProcessError,ET.ParseError):pass
        time.sleep(1)
    raise AssertionError("Expected app UI not found; labels="+repr(last[:80]))
def tap(root,label):
    hits=[n for n in root.iter("node") if n.attrib.get("package")==PKG and label in (n.attrib.get("text"),n.attrib.get("content-desc")) and n.attrib.get("enabled")=="true"]
    assert hits,("Missing UI control",label,labels(root)[:80])
    r=[int(x) for x in re.findall(r"\d+",hits[0].attrib["bounds"])];assert len(r)==4 and r[2]>r[0] and r[3]>r[1]
    adb("shell","input","tap",str((r[0]+r[2])//2),str((r[1]+r[3])//2))
def start_label(root):
    names=labels(root)
    if 'Start Market stall' in names:return 'Start Market stall'
    if 'Market stall' in names and names.count('Start job')==1:return 'Start job'
    return None
def wallet(root,expected):
    return next((x for x in labels(root) if re.fullmatch(r'[0-9,]+ CR',x)),None)==f'{expected} CR'
def reveal_start():
    for _ in range(10):
        root=nodes()
        label=start_label(root)
        if label:
            try:
                tap(root,label)
                return
            except AssertionError:
                pass
        # Fixed emulator viewport: scroll content, not navigation.
        adb("shell","input","swipe","540","1510","540","690","420")
        time.sleep(.6)
    raise AssertionError("Market stall start not reachable; labels="+repr(labels(root)))
def smoke(apk):
    assert os.environ.get("GITHUB_ACTIONS")=="true" and os.environ.get("RUNNER_ENVIRONMENT")=="github-hosted"
    print(adb("install",apk));adb("shell","svc","wifi","disable");adb("shell","svc","data","disable");adb("shell","cmd","connectivity","airplane-mode","enable")
    assert adb("shell","settings","get","global","airplane_mode_on")=="1"
    adb("shell","am","start","-W","-n",activity())
    root=wait_ui(lambda r,l:"Show me" in l and wallet(r,25))
    tap(root,"Show me")
    reveal_start()
    time.sleep(8)
    # The header is authoritative; the static 8 CR payout is not a balance.
    for _ in range(4):
        adb("shell","input","swipe","540","690","540","1510","350")
    root=wait_ui(lambda r,l:wallet(r,33),40)
    print("PASS actual non-debug offline accessibility touch and earned credit display")
    adb("shell","am","force-stop",PKG)
    adb("shell","am","start","-W","-n",activity())
    wait_ui(lambda r,l:wallet(r,33),60)
    print("PASS non-debug force-stop relaunch preserves credits")
    adb("shell","am","force-stop",PKG)
    print(adb("install","-r",apk))
    adb("shell","am","start","-W","-n",activity())
    wait_ui(lambda r,l:wallet(r,33),60)
    print("PASS same-version reinstall preserves credits (not version upgrade)")
    adb("shell","am","force-stop",PKG)
if __name__=="__main__":
    if sys.argv[1]=="sign-audit":sign_audit(*sys.argv[2:])
    elif sys.argv[1]=="smoke":smoke(sys.argv[2])
    else:raise SystemExit("unknown operation")
