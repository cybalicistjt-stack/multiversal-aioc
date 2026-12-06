"""Rehydrate exact candidate runtime from preserved text files without the master atlas."""
from pathlib import Path
import json,base64,hashlib,subprocess,sys
R=Path(__file__).resolve().parent
m=json.loads((R/'manifest.json').read_text());(R/'runtime').mkdir(exist_ok=True);(R/'svg').mkdir(exist_ok=True)
for row in m['illustrations']:(R/row['runtime']).write_bytes(base64.b64decode(row['base64'],validate=True))
for line in (R/'icons.txt').read_text().splitlines():
 if not line or line.startswith('#'):continue
 fam,key,label,d=line.split('|');svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><path d="{d}" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>\n';(R/f'svg/i-{fam}-{key}.svg').write_text(svg)
subprocess.run([sys.executable,'-m','unittest','-v','test_icons'],cwd=R,check=True)
