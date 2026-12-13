"""Unprivileged release checks. Installation belongs to the system package manager."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile
import urllib.request
from urllib.parse import urlsplit

CURRENT = '5.2'
PROJECT = 'Fupper19/MacAir-Control'
API = f'https://api.github.com/repos/{PROJECT}/releases/latest'

def version(value):
    if not re.fullmatch(r'[0-9]{1,5}\.[0-9]{1,5}(?:\.[0-9]{1,5})?', value):
        raise ValueError('version')
    parts = tuple(map(int, value.split('.')))
    return parts + (0,) * (3 - len(parts))

class Redirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        dest = urlsplit(newurl)
        if dest.scheme != 'https' or dest.hostname not in (
                'github.com','release-assets.githubusercontent.com','objects.githubusercontent.com'):
            raise ValueError('redirect')
        return super().redirect_request(req, fp, code, msg, headers, newurl)

def fetch(url, limit):
    req = urllib.request.Request(url, headers={'User-Agent':'MacAir-Control/'+CURRENT})
    with urllib.request.build_opener(Redirect).open(req, timeout=15) as result:
        data = result.read(limit+1)
        if not data or len(data)>limit:
            raise ValueError('size')
        return data

def latest():
    info = json.loads(fetch(API, 1024*1024))
    tag = info['tag_name']
    if info['prerelease'] or info['draft']:
        return None
    if not tag.startswith('v'):
        raise ValueError('tag')
    v = tag[1:]
    if version(v) <= version(CURRENT):
        return None
    names = {a['name'] for a in info['assets'] if a['state']=='uploaded'}
    if not {f'MacAir-Control-{v}.deb',f'SHA256SUMS-{v}'} <= names:
        raise ValueError('missing files')
    return v

def download(v, cache):
    if version(v)<=version(CURRENT):
        raise ValueError('old')
    base = f'https://github.com/{PROJECT}/releases/download/v{v}/'
    name = f'MacAir-Control-{v}.deb'
    sums = fetch(base+'SHA256SUMS-'+v, 16384).decode('ascii').splitlines()
    hashes = [line.split()[0] for line in sums
              if re.fullmatch('[a-fA-F0-9]{64}  '+re.escape(name),line)]
    data = fetch(base+name, 32*1024*1024)
    if hashes != [hashlib.sha256(data).hexdigest()]:
        raise ValueError('checksum')
    cache.mkdir(parents=True,exist_ok=True)
    file = Path(tempfile.mkdtemp(dir=cache))/name
    file.write_bytes(data)
    try:
        for field, expected in [('Package','macair-temperatur'),('Version',v+'-1'),('Architecture','all')]:
            if subprocess.check_output(['/usr/bin/dpkg-deb','-f',str(file),field],
                                       timeout=10,text=True).strip()!=expected:
                raise ValueError(field)
    except Exception:
        file.unlink(missing_ok=True)
        raise
    return file

def due(last, now):
    return not 0 <= now-last < 86400
