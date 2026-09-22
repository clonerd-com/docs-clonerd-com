"""Build a source release and a truthful get.clonerd.com catalog.
Never includes runtime credentials, databases, fonts, symlinks or invented binaries.
"""
import hashlib
import json
import zipfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1];VERSION='0.7.0';TARGET=ROOT/'deploy/get/releases'
DIRECTORIES={'server','web','contracts','generated','desktop','deploy','scripts','tests','docs','sources','previews','.github','offer','brand','coordination','subdomains','migration','packages','examples'}
ROOT_FILES={'README.md','START-HERE.html','CHANGELOG.md','RIGHTS-AND-SCOPE.md','requirements.txt','requirements-dev.txt','pytest.ini','package.json','Containerfile','.gitignore','.dockerignore','.containerignore'}
BLOCK_DIRS={'.git','.venv','.dev-data','__pycache__','.pytest_cache','node_modules','state','artifacts','releases','dist','build'}
BLOCK_SUFFIXES={'.ttf','.otf','.woff','.woff2','.eot','.key','.pem','.enc','.header','.pyc','.db','.sqlite','.sqlite3','.log'}
def safe_files():
    for p in sorted(ROOT.rglob('*')):
        if not p.is_file() or p.is_symlink():continue
        rel=p.relative_to(ROOT)
        if any(x in BLOCK_DIRS for x in rel.parts):continue
        if p.suffix.lower() in BLOCK_SUFFIXES or '.sqlite' in p.name or p.name=='.env' or p.name.endswith('.env'):continue
        if len(rel.parts)==1:
            if p.name in ROOT_FILES:yield p,rel
        elif rel.parts[0] in DIRECTORIES:
            if rel.as_posix()=='deploy/get/releases.json':continue
            yield p,rel

def catalog(source=None):
    artifacts=[source or {'id':'source','kind':'source','platform':'all','arch':'source','label':'Źródła · Python + backend + UI','status':'not-bundled','description':'Masz już rozpakowane źródła. Aby przygotować katalog get z nową paczką, uruchom python scripts/prepare-downloads.py.'}]
    for platform,arch,label in [('windows','x64','Windows · x64'),('macos','arm64','macOS · Apple Silicon'),('macos','x64','macOS · Intel'),('linux','x64','Linux · x64'),('linux','arm64','Linux · ARM64')]:
        artifacts.append({'id':platform+'-'+arch,'kind':'native','platform':platform,'arch':arch,'label':label,'status':'not-built','description':'Dołączony przepis budowania na platformie docelowej. Binarium nie zostało zbudowane, przetestowane ani podpisane.','signature_verified':False})
    artifacts.append({'id':'pwa','kind':'pwa','platform':'mobile-web','arch':'browser','label':'Telefon · PWA','status':'deployment-unverified','description':'Docelowo app.clonerd.com. Bez obowiązkowej instalacji. Domena i backend wymagają wdrożenia; nie potwierdzono ich działania publicznego.'})
    return {'schema':'clonerd.releases/v1','version':VERSION,'date':'2026-09-21','stage':'source-pilot','artifacts':artifacts,'api_catalog':'https://get.clonerd.com/v1/releases','openapi':'https://get.clonerd.com/openapi.yaml','note':'No native builds or deployment are claimed. Source requires Python and dependencies. SHA-256 is not a publisher signature.'}

def main():
    TARGET.mkdir(parents=True,exist_ok=True);archive=TARGET/f'clonerd-{VERSION}-source.zip'
    files=list(safe_files());records=[]
    with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for p,rel in files:
            z.write(p,'clonerd-platform/'+rel.as_posix());records.append({'path':rel.as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
        # A source archive cannot contain itself. Its get catalog has no broken source link.
        z.writestr('clonerd-platform/deploy/get/releases.json',json.dumps(catalog(),ensure_ascii=False,indent=2)+'\n')
        z.writestr('clonerd-platform/SOURCE-MANIFEST.json',json.dumps({'version':VERSION,'files':records},indent=2)+'\n')
    sha=hashlib.sha256(archive.read_bytes()).hexdigest();archive.with_suffix('.zip.sha256').write_text(f'{sha}  {archive.name}\n')
    source={'id':'source','kind':'source','platform':'all','arch':'source','label':'Źródła · Windows / macOS / Linux','status':'available','description':'Uruchamialny kod z backendem lokalnym, UI i skryptami startu. Wymaga Python 3.11+ i zależności. To nie podpisany instalator.','file':'releases/'+archive.name,'sha256':sha,'size':archive.stat().st_size,'signature_verified':False}
    (ROOT/'deploy/get/releases.json').write_text(json.dumps(catalog(source),ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'source_zip':str(archive),'bytes':archive.stat().st_size,'sha256':sha},indent=2))
    return archive
if __name__=='__main__':main()
