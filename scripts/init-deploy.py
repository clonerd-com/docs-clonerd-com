"""Generate fresh secrets once. Does not overwrite existing secrets or change DNS."""
import argparse
import base64
import os
import re
import secrets
from pathlib import Path

p=argparse.ArgumentParser();p.add_argument('--acme-email',required=True);p.add_argument('--litellm-image',required=True);p.add_argument('--out',default=str(Path(__file__).resolve().parents[1]/'deploy/.env'));a=p.parse_args()
if not re.fullmatch(r'[A-Za-z0-9._+@-]+',a.acme_email) or '@' not in a.acme_email:raise SystemExit('Invalid e-mail')
if not re.fullmatch(r'[A-Za-z0-9./_:@-]+',a.litellm_image):raise SystemExit('Invalid image reference')
values={'ACME_EMAIL':a.acme_email,'LITELLM_IMAGE':a.litellm_image,'CLONERD_INVITE_CODE':secrets.token_urlsafe(32),'CLONERD_VAULT_KEY':base64.urlsafe_b64encode(secrets.token_bytes(32)).decode(),'LITELLM_MASTER_KEY':'sk-'+secrets.token_hex(32),'LITELLM_SALT_KEY':secrets.token_hex(32),'POSTGRES_PASSWORD':secrets.token_hex(32),'CLONERD_OFFLINE_DAYS':'30'}
out=Path(a.out);out.parent.mkdir(parents=True,exist_ok=True)
fd=os.open(out,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
with os.fdopen(fd,'w') as f:f.write('\n'.join(f'{k}={v}' for k,v in values.items())+'\n')
print('Wrote',out,'(0600). Keep a private backup; do not rotate the salt by replacing it casually.')
if '@sha256:' not in a.litellm_image:print('WARNING: mutable image tag. Pin an approved digest before production.')
