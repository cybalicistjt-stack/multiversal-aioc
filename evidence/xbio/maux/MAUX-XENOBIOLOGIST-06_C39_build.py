from pathlib import Path
import hashlib,re,sys
src=Path(sys.argv[1]);out=Path(sys.argv[2]);base=src.read_text();assert hashlib.sha256(src.read_bytes()).hexdigest()=='c86c8adc8a6edb7af0188eb6243cc4cd53750c7aa4b38c46f59cec5866e434c5'
idx=base.index('/* MAUX-XENOBIOLOGIST-06: scene art');prefix=base[:idx];s=base[idx:]
def replace(old,new):
 global s
 assert s.count(old)==1,(old,s.count(old));s=s.replace(old,new)
replace('/* MAUX-XENOBIOLOGIST-06: scene art','''/* C39: stable specimen identity and optional personal history. */
.maux .specimen-profile{border-top:1px solid #36534e;padding-top:8px;margin-top:8px;font-size:13px;line-height:1.35;color:#c6ded5}
.maux .specimen-profile p{margin:5px 0}.maux .specimen-profile strong{color:#e5f6e8}.maux .identity-code{color:#b4c7c3;font-size:11px;white-space:nowrap}
/* MAUX-XENOBIOLOGIST-06: scene art''')
replace(' function sanctuaryView(){',''' function specimenProfile(c){const p=c.phenotype||{},history=[p.thermal>.2?'Warm-developed':p.thermal<-.2?'Cool-developed':'',p.moisture>.2?'Humid-developed':p.moisture<-.2?'Dry-developed':'',p.mana>.2?'Mana-developed':''].filter(Boolean);const ancestry=c.parents.length?'Generation '+c.generation+' · Parents '+c.parents.join(' + '):'Wild founder · Generation 0';return `<section class="specimen-profile" data-specimen-profile aria-label="Individual specimen history"><strong>Individual history</strong><p>${E(ancestry)}</p><p><strong>Development:</strong> ${E(history.join(' · ')||'No marked environmental expression')}.</p><p>Development reflects conditions during growth, not inherited genes.</p><p>${c.scanned?'Genome scanned · '+c.mutations.length+' recorded mutations':'Genome not scanned'}${c.attuned?' · Arcane attunement (not inherited)':''}</p></section>`}
 function sanctuaryView(){''')
replace('${E(a.name)} · ${a.health<60?', '${E(a.name)} ${E(a.id)} · ${a.health<60?')
replace('<h3>${E(c.name)} <small>${E(XBIO.stageLabel(c))}</small></h3>', '<h3 data-specimen-identity>${E(c.name)} <small>${E(XBIO.stageLabel(c))} <span class="identity-code">${E(c.id)}</span></small></h3>')
replace("c.attuned):''}</div>`;", "c.attuned):''}${specimenProfile(c)}</div>`;")
s=prefix+s
assert re.findall(r'<script>(.*?)</script>',s,re.S)[:2]==re.findall(r'<script>(.*?)</script>',base,re.S)[:2]
out.write_text(s);print(out.stat().st_size,hashlib.sha256(out.read_bytes()).hexdigest())
