"""Copy an existing native artifact into get catalog; SHA only, NOT code-signature verification."""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

root=Path(__file__).resolve().parents[1];p=argparse.ArgumentParser();p.add_argument('--file',type=Path,required=True);p.add_argument('--platform',choices=['windows','macos','linux'],required=True);p.add_argument('--arch',choices=['x64','arm64'],required=True);a=p.parse_args()
if not a.file.is_file() or not a.file.name.endswith(('.zip','.tar.gz')):raise SystemExit('Existing archive required')
path=root/'deploy/get/releases.json';catalog=json.loads(path.read_text());row=next((r for r in catalog['artifacts'] if r.get('platform')==a.platform and r.get('arch')==a.arch and r['kind']=='native'),None)
if not row:raise SystemExit('Unknown platform entry')
name=f'clonerd-0.7.0-{a.platform}-{a.arch}-unsigned'+('.tar.gz' if a.file.name.endswith('.tar.gz') else '.zip');out=root/'deploy/get/releases'/name;out.parent.mkdir(exist_ok=True);shutil.copyfile(a.file,out)
row.update(status='unsigned-built',file='releases/'+name,sha256=hashlib.sha256(out.read_bytes()).hexdigest(),size=out.stat().st_size,signature_verified=False)
path.write_text(json.dumps(catalog,indent=2,ensure_ascii=False)+'\n');print('Added real file. Still unsigned; no signing/notarization has been verified.')
