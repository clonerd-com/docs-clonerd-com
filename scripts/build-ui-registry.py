"""Build a closed, deterministic URI registry. No URI is converted into a filesystem path."""
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
def encoded(value):return json.dumps(value,ensure_ascii=False,indent=2)+'\n'
def main():
 catalog=json.loads((ROOT/'contracts/ui/catalog.json').read_text())
 state=json.loads((ROOT/'contracts/ui/state.schema.json').read_text())
 output=ROOT/'web/core/generated/catalog.js'
 output.parent.mkdir(parents=True,exist_ok=True)
 output.write_text('// Generated: python scripts/build-ui-registry.py\nexport const catalog = '+encoded(catalog).strip()+';\nexport const routeSchema = '+encoded(state).strip()+';\n')
 entries=[]
 for x in catalog['views']+catalog['widgets']:
  area='ui' if 'renderer' in x else 'widget'
  path=Path('generated')/area/x['id']/'clonerd.com/v1/proc.yaml'
  content=f'uri: {x["uri"]}\norganism: ui\nkind: task\norigin: builtin\ndesc: '+json.dumps(x.get('label',x.get('desc')),ensure_ascii=False)+'\n'
  full=ROOT/path;full.parent.mkdir(parents=True,exist_ok=True);full.write_text(content)
  entries.append({'uri':x['uri'],'manifest':str(path),'sha256':hashlib.sha256(content.encode()).hexdigest(),'binding':x.get('renderer',x['id']),'operation':'resolve','effect':'read-only-descriptor'})
 lock={'schema':'clonerd.ui.registry-lock/v1','catalog_sha256':hashlib.sha256((ROOT/'contracts/ui/catalog.json').read_bytes()).hexdigest(),'entries':entries}
 (ROOT/'contracts/ui/registry.lock.json').write_text(encoded(lock))
 print(f'Registry: {len(entries)} exact URI bindings')
if __name__=='__main__':main()
