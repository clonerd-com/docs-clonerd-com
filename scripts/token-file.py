"""Write a short-lived device access token to a private file for an authorized local client.
Stop Clonerd Desktop first: this tool holds the same installation lock.
No provider key or refresh token is exported. Token expires in <=15 minutes.
"""
import argparse
import getpass
import sys
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from desktop.instance import InstanceLock
from server.app import create_app
from server.config import Settings
from server.platform_crypto import atomic_private

p=argparse.ArgumentParser();p.add_argument('--data-dir',default=str(Path.home()/'.clonerd'));p.add_argument('--out',required=True);a=p.parse_args()
with InstanceLock(a.data_dir):
 app=create_app(Settings(data_dir=Path(a.data_dir)));node=app.state.node
 node.unlock(getpass.getpass('Hasło lokalnego odblokowania: '));token=node.access()
 out=Path(a.out).expanduser().resolve()
 if out.exists():raise SystemExit('Plik już istnieje. Usuń świadomie lub wskaż nową ścieżkę.')
 # HTTP header file usable by curl -H @file; never put a token in shell history.
 atomic_private(out,'Authorization: Bearer '+token+'\n')
 print('Zapisano prywatny plik nagłówka. Token jest krótkotrwały; usuń plik po użyciu.')
