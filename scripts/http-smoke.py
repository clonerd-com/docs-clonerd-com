"""Actual loopback HTTP integration for mandatory identity and opt-in metadata sync.
Ephemeral data, no external provider request, no production DNS or credentials.
"""
import json
import socket
import sys
import tempfile
import threading
import time
import uuid
from contextlib import contextmanager
from pathlib import Path

import httpx
import uvicorn

ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from server.app import create_app
from server.config import Settings


@contextmanager
def running(settings,listener):
    app=create_app(settings);server=uvicorn.Server(uvicorn.Config(app,log_level='error',access_log=False,proxy_headers=False))
    thread=threading.Thread(target=server.run,kwargs={'sockets':[listener]},daemon=True);thread.start()
    for _ in range(100):
        if server.started:break
        time.sleep(.05)
    if not server.started:raise RuntimeError('Test server did not start')
    try:yield app
    finally:server.should_exit=True;thread.join(7);listener.close()
def listener():
    s=socket.socket();s.bind(('127.0.0.1',0));s.listen(128)
    return s,'http://127.0.0.1:'+str(s.getsockname()[1])
def main():
    checks=[]
    def ok(condition,name):
        assert condition,name
        checks.append(name);print('OK',name)
    with tempfile.TemporaryDirectory(prefix='clonerd-http-') as temp:
        cs,cu=listener();ls,lu=listener()
        common={'cloud_url': cu,'allow_insecure_cloud': True,'secure_cookie': False,'sync_interval': 99999,'identity_required': True}
        cloud=Settings(role='cloud',data_dir=Path(temp)/'cloud',public_url=cu,invite_code='test-only-invite',**common)
        local=Settings(role='local',data_dir=Path(temp)/'local',public_url=lu,**common)
        with running(cloud,cs),running(local,ls):
            with httpx.Client(base_url=cu,headers={'Origin':cu},trust_env=False,timeout=20) as c,httpx.Client(base_url=lu,headers={'Origin':lu},trust_env=False,timeout=20) as l:
                ok(c.get('/healthz').json()['role']=='cloud' and l.get('/healthz').json()['role']=='local','two independent HTTP backends')
                password='Temporary testing password 2026!'
                user=c.post('/api/auth/register',json={'name':'HTTP QA','email':'qa@example.com','password':password,'invite':'test-only-invite'});user.raise_for_status();c.headers['X-CSRF-Token']=user.json()['csrf']
                ok(l.post('/api/auth/register',json={'name':'Local','email':'local@example.com','password':password}).status_code==403,'local registration blocked; central account mandatory')
                start=l.post('/api/local/activate',json={'label':'HTTP device','platform':'linux','unlock_password':password});start.raise_for_status();code=start.json()['user_code']
                ok(c.get('/api/identity/grants/'+code).status_code==200,'device code reaches the central approval view')
                a=c.post('/api/identity/approve',json={'code':code,'confirm':True});a.raise_for_status()
                done=l.post('/api/local/complete',json={});done.raise_for_status();l.headers['X-CSRF-Token']=done.json()['user']['csrf']
                ok(done.json()['user']['id']==user.json()['id'],'proof-bound activation retains central owner UUID')
                ok(done.json()['status']['offline_valid'],'signed offline lease verified over actual transport')
                ok(not l.get('/api/sync/status').json().get('linked'),'activation does not enable data synchronization')
                mutation={'id':str(uuid.uuid4()),'kind':'host','data':{'name':'Local HTTP host','address':'127.0.0.1','arch':'amd64','location':'local'},'expected_version':0,'deleted':False}
                plan=l.post('/api/plans',json={'action':'record.save','payload':mutation});plan.raise_for_status()
                ok(l.get('/api/records').json()['records']==[],'preparing plan has no side effects')
                execute=l.post('/api/plans/'+plan.json()['id']+'/execute',json={'confirm':True});execute.raise_for_status()
                ok(execute.json()['state']=='succeeded' and c.get('/api/records').json()['records']==[],'local save remains local before sync consent')
                enable=l.post('/api/local/sync/enable',json={'confirm':True});enable.raise_for_status()
                sync=l.post('/api/sync/run',json={});sync.raise_for_status()
                remote=c.get('/api/records').json()['records'];ok(len(remote)==1 and remote[0]['data']['name']=='Local HTTP host','explicit metadata push authenticates with device identity')
                updated={**mutation,'data':{**remote[0]['data'],'name':'Updated centrally'},'expected_version':remote[0]['version']}
                c.post('/api/records',json=updated).raise_for_status();l.post('/api/sync/run',json={}).raise_for_status()
                ok(l.get('/api/records').json()['records'][0]['data']['name']=='Updated centrally','cloud edit pulled back to local')
                did=c.get('/api/identity/devices').json()['devices'][0]['id']
                c.post('/api/identity/devices/'+did+'/revoke',json={'confirm':True}).raise_for_status()
                ok(l.get('/api/records').status_code==200,'previous offline lease remains valid before online revocation contact')
                ok(l.post('/api/local/renew',json={'password':password}).status_code==401,'online renewal observes revocation')
                ok(l.get('/api/records').status_code==401,'local access locked after known revocation')
    report={'release':'0.7.0','transport':'actual loopback HTTP; no mocks between local and cloud','passed':len(checks),'checks':checks}
    out=ROOT/'docs/reports/http-0.3.json';out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(report,indent=2)+'\n');print('PASSED',len(checks))
if __name__=='__main__':main()
