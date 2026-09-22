"""Consistent SQLite backup; output contains private account and device metadata."""
import argparse
import os
import sqlite3
from pathlib import Path


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--database',type=Path,default=Path.home()/'.clonerd/control.sqlite3')
    p.add_argument('--output',type=Path,required=True)
    args=p.parse_args()
    if not args.database.is_file():p.error('Database does not exist')
    if args.output.exists():p.error('Refusing to overwrite an existing file')
    os.umask(0o077)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    fd=os.open(args.output,os.O_CREAT|os.O_EXCL|os.O_WRONLY,0o600);os.close(fd)
    try:
        with sqlite3.connect(args.database.resolve().as_uri()+'?mode=ro',uri=True) as source:
            with sqlite3.connect(args.output) as target:
                source.backup(target)
                if target.execute('PRAGMA integrity_check').fetchone()[0]!='ok':
                    raise RuntimeError('Backup integrity check failed')
    except BaseException:
        args.output.unlink(missing_ok=True)
        raise
    print(f'Backup created: {args.output}. Treat it as a secret; encrypt before transfer.')

if __name__=='__main__':main()
