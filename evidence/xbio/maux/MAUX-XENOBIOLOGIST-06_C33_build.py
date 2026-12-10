from pathlib import Path
import hashlib,re,sys
src=Path(sys.argv[1]);out=Path(sys.argv[2]);base=src.read_text();assert hashlib.sha256(src.read_bytes()).hexdigest()=='413a6d4bcff380db3d688a415ba0299d11231ed91d17d5b71d5663a9e3673791'
idx=base.index('const legacyRender=render');prefix=base[:idx];s=base[idx:]
def replace(old,new):
 global s
 assert s.count(old)==1,(old,s.count(old));s=s.replace(old,new)
replace("function enableAudio(){if(!audioCtx)","function enableAudio(){if(!audioPrefs.effects&&!audioPrefs.ambience)return;if(!audioCtx)")
start=s.index('function syncAmbience()');end=s.index('function sound(kind)',start)
old=s[start:end]
new="""function stopAmbience(){if(!ambientNodes)return;const a=ambientNodes;ambientNodes=null;a.gain.disconnect();for(const n of a.nodes){try{n.osc.stop()}catch(_){}n.osc.disconnect();n.gain.disconnect()}}
function syncAmbience(){if(!audioCtx||audioCtx.state==='closed')return;const inactive=paused||document.hidden||title;if(inactive||!audioPrefs.ambience){stopAmbience()}else{if(!ambientNodes){let gain=audioCtx.createGain();gain.gain.value=0;gain.connect(audioCtx.destination);let nodes=[82.41,123.47].map((f,i)=>{let o=audioCtx.createOscillator(),g=audioCtx.createGain();o.type='sine';o.frequency.value=f;g.gain.value=i?.3:.7;o.connect(g).connect(gain);o.start();return {osc:o,gain:g}});ambientNodes={gain,nodes}}ambientNodes.gain.gain.setTargetAtTime(audioPrefs.ambience*.00025,audioCtx.currentTime,.08)}if(inactive||!audioPrefs.effects){for(let n of effectNodes)try{n.stop()}catch(_){}}}
"""
replace(old,new)
replace("if(op==='title'){closeMenu();title=true;render();syncAmbience();return}","if(op==='title'){title=true;closeMenu();render();syncAmbience();return}")
replace("if(op==='resume')return closeMenu();","if(op==='resume'){closeMenu();if(!title)enableAudio();return}")
s=prefix+s
assert re.findall(r'<script>(.*?)</script>',s,re.S)[:2]==re.findall(r'<script>(.*?)</script>',base,re.S)[:2]
out.write_text(s);print(out.stat().st_size,hashlib.sha256(out.read_bytes()).hexdigest())
