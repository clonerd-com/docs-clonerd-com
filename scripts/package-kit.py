"""Build and verify the complete distributable. Full code + working get source download."""
import argparse
import hashlib
import importlib.util
import json
import zipfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
def main():
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=ROOT.parent/'clonerd-platform-0.7.0.zip');a=p.parse_args()
    spec=importlib.util.spec_from_file_location('downloads',ROOT/'scripts/prepare-downloads.py');d=importlib.util.module_from_spec(spec);spec.loader.exec_module(d)
    source=d.main();files=list(d.safe_files())
    for f in [ROOT/'deploy/get/releases.json',source,source.with_suffix('.zip.sha256')]:files.append((f,f.relative_to(ROOT)))
    records=[{'path':rel.as_posix(),'bytes':f.stat().st_size,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()} for f,rel in files]
    (ROOT/'MANIFEST.json').write_text(json.dumps({'name':'Clonerd Platform','version':'0.7.0','stage':'source-pilot','files':records},ensure_ascii=False,indent=2)+'\n')
    files.append((ROOT/'MANIFEST.json',Path('MANIFEST.json')))
    (ROOT/'SHA256SUMS.txt').write_text(''.join(f'{hashlib.sha256(f.read_bytes()).hexdigest()}  {rel.as_posix()}\n' for f,rel in files))
    files.append((ROOT/'SHA256SUMS.txt',Path('SHA256SUMS.txt')))
    a.output.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(a.output,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for f,rel in sorted(files,key=lambda x:x[1].as_posix()):z.write(f,'clonerd-platform/'+rel.as_posix())
    with zipfile.ZipFile(a.output) as z:
        if z.testzip():raise RuntimeError('ZIP CRC failed')
        if len(set(z.namelist()))!=len(z.namelist()):raise RuntimeError('Duplicate file path')
        for name in z.namelist():
            f=Path(name)
            if f.suffix.lower() in d.BLOCK_SUFFIXES or f.name=='.env' or '.sqlite' in f.name:raise RuntimeError('Forbidden artifact '+name)
        for r in records:
            if hashlib.sha256(z.read('clonerd-platform/'+r['path'])).hexdigest()!=r['sha256']:raise RuntimeError('Manifest mismatch')
    with zipfile.ZipFile(source) as z:
        if z.testzip():raise RuntimeError('Nested source CRC failed')
        for name in z.namelist():
            f=Path(name)
            if f.suffix.lower() in d.BLOCK_SUFFIXES or f.name=='.env':raise RuntimeError('Forbidden nested artifact')
    manifest=json.loads((ROOT/'deploy/get/releases.json').read_text())
    for entry in manifest['artifacts']:
        if entry['status'] in ('available','unsigned-built'):
            f=ROOT/'deploy/get'/entry['file']
            if not f.is_file() or hashlib.sha256(f.read_bytes()).hexdigest()!=entry['sha256']:raise RuntimeError('Broken get download')
        elif entry['kind']=='native' and 'file' in entry:raise RuntimeError('Invented native URL')
    sha=hashlib.sha256(a.output.read_bytes()).hexdigest();a.output.with_suffix('.zip.sha256').write_text(f'{sha}  {a.output.name}\n')
    result={'zip':str(a.output),'files':len(files),'bytes':a.output.stat().st_size,'sha256':sha,'source_files':len(records)-3,'checks':'CRC, manifest hashes, real download path, no fonts or runtime secrets'}
    print(json.dumps(result,indent=2))
if __name__=='__main__':main()
