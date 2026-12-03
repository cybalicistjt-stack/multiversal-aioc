"""Research-only reproduction. Usage: python ncct_r18_calibration.py OWNER.zip
Requires numpy and scikit-learn (tested 1.8.0). No network or source mutation.
"""
import base64, collections, gzip, hashlib, json, math, re, sys, zipfile
from fractions import Fraction
import numpy as np
from sklearn.linear_model import Ridge
from sklearn.model_selection import LeaveOneGroupOut
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

with zipfile.ZipFile(sys.argv[1]) as z:
    raw=z.read(z.namelist()[0])
assert hashlib.sha256(raw).hexdigest()=="4fb4727bdee3546ef4e50f821fe0f3e1963652c17b09141c1eae7da0a13bdccf"
payloads=dict(re.findall(r'<script[^>]*id="payload-([^"]+)"[^>]*>(.*?)</script>',raw.decode(),re.S))
original=json.loads(gzip.decompress(base64.b64decode(payloads["corpus-originalEntities"])))
src=[x for x in original if x["kind"]=="Source stat block" and x["category"] in ("Creature","Stage / variant / form","Swarm / group")]
def number(v):
    try:
        n=float(Fraction(str(v).strip()))
        return n if math.isfinite(n) else None
    except (ValueError, ZeroDivisionError, OverflowError):
        return None
def norm(x): return re.sub(r"\W+"," ",x["name"].casefold()).strip()
ng=collections.defaultdict(set)
for x in src: ng[norm(x)].add(x["sourceGroup"])
rows=[]; reject=collections.Counter(); seen=set()
for x in src:
    h,a,c=map(number,[x["hp"],x["ac"],x["cr"]]); name=norm(x); g=x["sourceGroup"]
    if None in (h,a,c) or h<=0 or a<0 or c<0:
        reject["invalid numeric core"]+=1; continue
    if len(ng[name])>1:
        reject["cross-group same name"]+=1; continue
    key=(g,name,h,a,c)
    if key in seen:
        reject["within-group exact duplicate"]+=1; continue
    seen.add(key)
    rows.append(dict(id=x["id"],name=x["name"],g=g,hp=h,ac=a,cr=c,actions=x.get("actions") or ""))
assert len(src)==852 and len(rows)==846
X=np.array([[math.log1p(r["hp"]),r["ac"]] for r in rows])
y=np.log1p([r["cr"] for r in rows]); g=np.array([r["g"] for r in rows])
labels=np.expm1(y); logo=LeaveOneGroupOut()
def fitpred(X,y,tr,te,n):
    if n==0: return np.repeat(np.median(y[tr]),len(te))
    return make_pipeline(StandardScaler(),Ridge(alpha=1)).fit(X[tr,:n],y[tr]).predict(X[te,:n])
def metrics(p,y):
    e=abs(np.maximum(0,np.expm1(p))-np.expm1(y))
    return dict(mae=float(e.mean()),median_ae=float(np.median(e)),rmse=float(np.sqrt(np.mean(e*e))),within1=float(np.mean(e<=1)),within2=float(np.mean(e<=2)),log_mae=float(np.mean(abs(p-y))))
pred={n:np.empty(len(y)) for n in (0,1,2)}
lo=np.empty(len(y)); hi=np.empty(len(y)); per=[]
for tr,te in logo.split(X,y,g):
    for n in pred: pred[n][te]=fitpred(X,y,tr,te,n)
    errors=[]
    for a,b in logo.split(X[tr],y[tr],g[tr]):
        errors.extend(abs(y[tr[b]]-fitpred(X,y,tr[a],tr[b],2)))
    q=np.quantile(errors,.9,method="higher"); p=pred[2][te]
    lo[te]=np.maximum(0,np.expm1(p-q)); hi[te]=np.expm1(p+q)
    per.append(dict(source=str(g[te[0]]),n=len(te),mae=metrics(p,y[te])["mae"],coverage=float(np.mean((labels[te]>=lo[te]-1e-9)&(labels[te]<=hi[te]+1e-9)))))
def coefficients(X,y):
    m=make_pipeline(StandardScaler(),Ridge(alpha=1)).fit(X,y)
    c=m[1].coef_/m[0].scale_
    return dict(intercept=float(m[1].intercept_-c@m[0].mean_),coefficients=c.tolist())
rr=[]
for i,r in enumerate(rows):
    t=r["actions"]
    hits=[float(s) for s in re.findall(r"\bHit:\s*(\d+(?:\.\d+)?)\s*\(\s*\d+d\d+",t,re.I)]
    bonus=[int(s) for s in re.findall(r"([+-]\d+)\s+to hit\b",t,re.I)]
    if hits and bonus: rr.append((i,max(hits),max(bonus)))
assert len(rr)==435
idx=np.array([i for i,_,_ in rr]); xo=np.array([[*X[i],math.log1p(h),b] for i,h,b in rr]); yo=y[idx]; go=g[idx]
p2={n:np.empty(len(idx)) for n in (1,2,4)}
for tr,te in logo.split(xo,yo,go):
    for n in p2: p2[n][te]=fitpred(xo,yo,tr,te,n)
result=dict(n=len(rows),reject=dict(reject),groups=dict(collections.Counter(g)),metrics={n:metrics(p,y) for n,p in pred.items()},coverage=float(np.mean((labels>=lo-1e-9)&(labels<=hi+1e-9))),median_width=float(np.median(hi-lo)),per_source=per,fit=coefficients(X,y),q90=float(np.quantile(abs(y-pred[2]),.9,method="higher")),offense_n=len(rr),offense_metrics={n:metrics(p,yo) for n,p in p2.items()},offense_fit=coefficients(xo,yo))
assert abs(result["metrics"][2]["mae"]-1.5493323253085274)<1e-8
assert abs(result["offense_metrics"][4]["mae"]-1.2071918861375257)<1e-8
assert result["offense_fit"]["coefficients"][2]<0
print(json.dumps(result,indent=2))
