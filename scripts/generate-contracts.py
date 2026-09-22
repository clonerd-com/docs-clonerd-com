#!/usr/bin/env python3
from __future__ import annotations

import copy
import json
import sys
import tempfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
import yaml

from server.app import create_app
from server.config import Settings

VERSION='0.7.0'
FILTERS={
 'api': lambda p: p.startswith('/v1/process') or p in {'/v1/catalog','/v1/events','/healthz','/v1/menu'},
 'control': lambda p: p.startswith('/api/') or p in {'/healthz','/contracts/intents.json'},
 'identity': lambda p: p.startswith(('/api/identity/', '/api/local/')) or p == '/.well-known/clonerd-identity',
 'host': lambda p: p.startswith('/v1/hosts'),
 'pay': lambda p: p.startswith('/v1/pay'),
 'proxy': lambda p: p in {'/v1/models','/v1/chat/completions'},
 'releases': lambda p: p.startswith('/v1/releases'),
 'operator': lambda p: p.startswith('/v1/operator'),
 'status': lambda p: p in {'/healthz','/status','/status.json'},
 'mcp': lambda p: p=='/mcp',
}

def filtered(master,name,predicate):
 out=copy.deepcopy(master)
 out['info']['title']=f"Clonerd {name.title()} API"
 out['paths']={p:v for p,v in master['paths'].items() if predicate(p)}
 out['servers']=[{'url':f'https://{domain_for(name)}'}]
 out['x-clonerd-surface']=name
 return out

def domain_for(name):
 return {'api':'api.clonerd.com','control':'user.clonerd.com','identity':'user.clonerd.com','host':'host.clonerd.com','pay':'pay.clonerd.com','proxy':'proxy.clonerd.com','releases':'get.clonerd.com','operator':'do.clonerd.com','status':'status.clonerd.com','mcp':'mcp.clonerd.com'}[name]

def write_json(path,obj):
 path.parent.mkdir(parents=True,exist_ok=True)
 path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n")

def write_yaml(path,obj):
 path.parent.mkdir(parents=True,exist_ok=True)
 path.write_text(yaml.safe_dump(obj,sort_keys=False,allow_unicode=True,width=120))

def main():
 with tempfile.TemporaryDirectory(prefix='clonerd-contracts-') as td:
  settings=Settings(role='local',data_dir=Path(td),public_url='http://127.0.0.1:8790',cloud_url='https://user.clonerd.com',allow_insecure_cloud=True,identity_required=False)
  app=create_app(settings)
  master=app.openapi()
 master['info']['version']=VERSION
 outdir=ROOT/'contracts/openapi'
 write_json(outdir/'master.v1.json',master)
 write_yaml(outdir/'master.v1.yaml',master)
 write_json(ROOT/'contracts/openapi.json',master) # backwards-compatible path
 for name,pred in FILTERS.items():
  spec=filtered(master,name,pred)
  write_json(outdir/f'{name}.v1.json',spec)
  write_yaml(outdir/f'{name}.v1.yaml',spec)
 mapping={
  'api.clonerd.com':'master',
  'user.clonerd.com':'control',
  'app.clonerd.com':'control',
  'host.clonerd.com':'host',
  'pay.clonerd.com':'pay',
  'proxy.clonerd.com':'proxy',
  'get.clonerd.com':'releases',
  'do.clonerd.com':'operator',
  'status.clonerd.com':'status',
  'mcp.clonerd.com':'mcp',
 }
 for domain,surface in mapping.items():
  target=ROOT/'subdomains'/domain/'openapi.yaml'
  write_yaml(target, filtered(master,surface,FILTERS[surface]) if surface!='master' else master)
 # get is served from deploy/get, so publish its contract alongside releases.json.
 write_yaml(ROOT/'deploy/get/openapi.yaml',filtered(master,'releases',FILTERS['releases']))
 print(f"generated master + {len(FILTERS)} surface OpenAPI contracts")

if __name__=='__main__':main()
