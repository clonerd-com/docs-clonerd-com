#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
spec=json.loads((ROOT/'contracts/openapi/master.v1.json').read_text())
ops={}
for path,item in spec['paths'].items():
 for method,op in item.items():
  if method not in {'get','post','put','patch','delete'}:continue
  oid=op.get('operationId')
  if oid:ops[oid]={'method':method.upper(),'path':path,'surface':op.get('x-clonerd-surface'),'process':op.get('x-clonerd-process')}
out=ROOT/'packages/clonerd-sdk/src/clonerd_sdk/generated_api.py'
out.write_text('# Generated from contracts/openapi/master.v1.json; do not edit.\nOPERATIONS = '+repr(dict(sorted(ops.items())))+'\n')
print(f'generated {len(ops)} operation mappings -> {out}')
