import argparse, base64, gzip, hashlib, json, re, subprocess, tempfile
from html.parser import HTMLParser
from pathlib import Path

class Scripts(HTMLParser):
    def __init__(self):
        super().__init__(); self.items=[]; self.current=None
    def handle_starttag(self, tag, attrs):
        if tag=='script': self.current=[dict(attrs),[]]
    def handle_data(self, data):
        if self.current is not None: self.current[1].append(data)
    def handle_endtag(self, tag):
        if tag=='script' and self.current is not None:
            self.items.append((self.current[0],''.join(self.current[1]))); self.current=None

def audit(source):
    raw=source.read_bytes(); parser=Scripts(); parser.feed(raw.decode('utf8'))
    rows=[]; errors=[]; executable=[]; ids=[]; route_groups=None; source_manifest=None
    for index,(attrs,code) in enumerate(parser.items):
        kind=attrs.get('type','javascript'); identity=attrs.get('id')
        row={'index':index,'id':identity,'type':kind,'bytes':len(code.encode()),'sha256':hashlib.sha256(code.encode()).hexdigest()}
        if identity: ids.append(identity)
        if kind=='application/octet-stream':
            try:
                data=base64.b64decode(''.join(code.split()),validate=True)
                encoding='gzip+base64' if data[:2]==b'\x1f\x8b' else 'base64'
                if encoding=='gzip+base64': data=gzip.decompress(data)
                row.update(encoding=encoding,decoded_bytes=len(data),decoded_sha256=hashlib.sha256(data).hexdigest())
            except Exception as error: errors.append({'index':index,'kind':'embedded_decode','error':type(error).__name__})
        elif kind in ('application/json','application/ld+json'):
            try: json.loads(code)
            except ValueError: errors.append({'index':index,'kind':'invalid_json'})
        elif kind in ('javascript','text/javascript','application/javascript','module'):
            executable.append((index,code))
            match=re.search(r'const MVUI_GROUPS=(\[.*?\]);',code)
            if match: route_groups=json.loads(match.group(1))
            match=re.search(r'const SOURCES=(\[.*?\]);',code)
            if match: source_manifest=json.loads(match.group(1))
        rows.append(row)
    syntax=[]
    with tempfile.TemporaryDirectory() as directory:
        for index,code in executable:
            target=Path(directory)/f'script-{index}.js';target.write_text(code)
            result=subprocess.run(['node','--check',str(target)],capture_output=True,text=True)
            syntax.append({'index':index,'passed':result.returncode==0})
            if result.returncode: errors.append({'index':index,'kind':'syntax','error':result.stderr[-700:]})
    duplicate_ids=sorted({identity for identity in ids if ids.count(identity)>1})
    if duplicate_ids: errors.append({'kind':'duplicate_script_ids','ids':duplicate_ids})
    return {'source':source.name,'source_sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw),
        'script_count':len(rows),'embedded_block_count':sum(row['type']=='application/octet-stream' for row in rows),
        'route_groups':route_groups,'route_count':sum(len(group[1]) for group in route_groups or []),
        'legacy_source_manifest':source_manifest,'scripts':rows,'syntax':syntax,'errors':errors,
        'proof_boundary':'Static decoding, source identity, route inventory and JavaScript syntax only. No runtime, cross-device, native storage, rights or account acceptance.'}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    report=audit(a.source);a.output.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({key:report[key] for key in ('source_sha256','bytes','script_count','embedded_block_count','route_count','errors')}))
    print('SYNTAX',sum(x['passed'] for x in report['syntax']),'/',len(report['syntax']))
    raise SystemExit(bool(report['errors']))
