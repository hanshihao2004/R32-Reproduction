"""Restore one or more R32 archives in a new directory, using Python 3.12+."""
from pathlib import Path
import posixpath, argparse, hashlib, json, os, subprocess, tarfile, gzip
from contextlib import ExitStack

ROOT = Path(__file__).resolve().parent
REPO = 'hanshihao2004/R32-Reproduction'

def digest(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

class Volumes:
    def __init__(self, files):
        self.it = iter(files)
        self.current = None

    def read(self, n):
        buf = bytearray()
        while len(buf) < n:
            if self.current is None:
                p = next(self.it, None)
                if p is None:
                    break
                self.current = p.open('rb')
            block = self.current.read(n-len(buf))
            if block:
                buf.extend(block)
            else:
                self.current.close()
                self.current = None
        return bytes(buf)

def restore(group, args):
    inventory = json.loads((ROOT/'volumes.json').read_text())[group]
    files = []
    for name, size, sha in inventory:
        p = args.parts/name
        if args.download and not p.exists():
            subprocess.run(['gh','release','download','archive-v1','-R',REPO,
                            '-p',name,'-D',str(args.parts)], check=True)
        if p.stat().st_size != size or digest(p) != sha:
            raise ValueError(f'Invalid part {p}')
        files.append(p)
    expected = {group+'/'+r:(size,h,link) for r,size,h,link in
                json.loads((ROOT/(group+'.json')).read_text())}
    seen = set()
    if not args.check:
        args.output.mkdir(parents=True,exist_ok=True)
        (args.output/group).mkdir(exist_ok=False)
    with gzip.GzipFile(fileobj=Volumes(files),mode='rb') as data:
        with tarfile.open(fileobj=data,mode='r|',bufsize=2**20) as tar:
            for item in tar:
                if item.name not in expected or item.name in seen:
                    raise ValueError(item.name)
                size,sha,link = expected[item.name]
                if link:
                    ref = posixpath.normpath(posixpath.join(posixpath.dirname(item.name),link))
                    if not item.issym() or item.linkname != link or expected[ref][:2] != (size,sha):
                        raise ValueError(item.name)
                elif item.isreg() or item.islnk():
                    if args.check:
                        if item.islnk():
                            assert expected[item.linkname][:2] == (size,sha)
                        else:
                            with tar.extractfile(item) as stream:
                                if item.size != size or hashlib.file_digest(stream,'sha256').hexdigest()!=sha:
                                    raise ValueError(item.name)
                else:
                    raise ValueError(item.name)
                if not args.check:
                    tar.extract(item,args.output,filter='data')
                seen.add(item.name)
        while data.read(2**20):
            pass
    if seen != expected.keys():
        raise ValueError('Missing files')
    if not args.check:
        for name,(size,sha,link) in expected.items():
            p = args.output/name
            if p.stat().st_size != size or digest(p)!=sha:
                raise ValueError(name)
    print(group,len(seen),'OK',flush=True)

if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--parts',type=Path,default=Path('assets'))
    parser.add_argument('--output',type=Path,default=Path('restored'))
    parser.add_argument('--download',action='store_true')
    parser.add_argument('--check',action='store_true',help='verify archive without extracting')
    parser.add_argument('groups',nargs='*')
    args=parser.parse_args()
    for group in args.groups or ['reports','windows','wsl']:
        restore(group,args)

