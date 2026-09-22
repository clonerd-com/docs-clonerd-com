"""Disposable two-process local/cloud simulator. No external account or deployment."""
import argparse
import os
import secrets
import subprocess
import sys
import time
from pathlib import Path

root=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser()
p.add_argument('--data-dir',default=str(root/'.dev-data'))
p.add_argument('--cloud-port',type=int,default=8891)
p.add_argument('--local-port',type=int,default=8790)
a=p.parse_args();data=Path(a.data_dir).resolve();data.mkdir(parents=True,exist_ok=True)
invite=secrets.token_urlsafe(24)
base={**os.environ,'CLONERD_ALLOW_INSECURE_CLOUD':'true','CLONERD_SECURE_COOKIE':'false','CLONERD_IDENTITY_REQUIRED':'true','CLONERD_CLOUD_URL':f'http://localhost:{a.cloud_port}','CLONERD_LOCAL_EXECUTION':'false'}
children=[]
try:
 for role,port,hostname in [('cloud',a.cloud_port,'localhost'),('local',a.local_port,'127.0.0.1')]:
  env={**base,'CLONERD_ROLE':role,'CLONERD_PUBLIC_URL':f'http://{hostname}:{port}','CLONERD_DATA_DIR':str(data/role),'CLONERD_INVITE_CODE':invite if role=='cloud' else ''}
  children.append(subprocess.Popen([sys.executable,'-m','server','--port',str(port)],cwd=root,env=env))
 print('\nDEVELOPMENT ONLY — no DNS or VPS deployment')
 print(f'Cloud identity: http://localhost:{a.cloud_port}/?mode=user&source=live&panel=auth&tour=off')
 print(f'Device app:     http://127.0.0.1:{a.local_port}/?mode=user&source=live&panel=auth&tour=off')

 print('One-session registration invite (not saved to repository):',invite)
 print('Use different hostnames to separate browser cookies. Ctrl+C stops both processes.',flush=True)
 while all(c.poll() is None for c in children):time.sleep(.5)
finally:
 for c in children:
  if c.poll() is None:c.terminate()
 for c in children:
  try:c.wait(timeout=8)
  except subprocess.TimeoutExpired:c.kill()
