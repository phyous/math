"""Audit a projection in the published challenge. Reads data only. No Lean proof checking.
Run with Python 3.11+ and an uncompressed, verified challenge export as the first argument.
The integer indices are specific to this file and are bound to its full SHA-256 below.
"""
import sys,hashlib,json,mmap,re
from functools import lru_cache
from pathlib import Path
digest='8877c7ea795aab5af1b892d4075718b2ac6d5c36be3914a2c45814faa4363803'
path=Path(sys.argv[1] if len(sys.argv)>1 else 'challenge.ndjson')
with path.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
assert sha==digest and __debug__
fd=path.open('rb')
buf=mmap.mmap(fd.fileno(),0,access=mmap.ACCESS_READ)
def line(position):
    assert position>=0
    return json.loads(buf[buf.rfind(b'\n',0,position)+1:buf.find(b'\n',position)])
@lru_cache(None)
def index(kind,i):
    # IDs of names and expressions increase within each respective stream.
    lo=0;hi=len(buf)
    pattern=b'"'+kind.encode()+b'":'
    while hi-lo>10000:
        mid=(lo+hi)//2
        at=buf.find(pattern,mid,hi)
        if at<0:
            hi=mid+len(pattern)
            continue
        obj=line(at)
        n=obj[kind]
        if n==i:return obj
        if n>i:hi=mid+len(pattern)
        else:lo=at+1
    at=buf.find(pattern+str(i).encode(),lo,min(len(buf),hi+64))
    while at>=0 and at<hi+64:
        obj=line(at)
        if obj[kind]==i:return obj
        at=buf.find(pattern+str(i).encode(),at+1,min(len(buf),hi+64))
    raise ValueError((kind,i,lo,hi))
def expr(i):return index('ie',i)
@lru_cache(None)
def name(i):
    if i==0:return ''
    v=index('in',i)
    u=v.get('str',v.get('num'))
    return '.'.join(filter(None,(name(u['pre']),u.get('str',str(u.get('i'))))))
def decl(ty,id):
    t=line(buf.find(('{"'+ty+'":{"all":['+str(id)+']').encode()))[ty]
    assert t['name']==id
    return t
def describe(i,depth=120):
    e=expr(i)
    if depth==0:return '...'
    if 'const' in e:return name(e['const']['name'])
    if 'bvar' in e:return '#'+str(e['bvar'])
    if 'lit' in e:return str(e['lit'])
    if 'app' in e:
        args=[]
        while 'app' in e:
            args.append(e['app']['arg'])
            i=e['app']['fn'];e=expr(i)
        return '('+describe(i,depth-1)+' '+' '.join(describe(a,depth-1) for a in args[::-1])+')'
    for typ,sym in [('forallE','forall'),('lam','fun')]:
        if typ in e:
            return '('+sym+' '+name(e[typ]['name'])+' '+describe(e[typ]['type'],depth-1)+' '+describe(e[typ]['body'],depth-1)+')'
    return str(e)
T=619222
assert name(T)=='Results.riemann_hypothesis_standard_and_pairs'
print(sha)
print('Declaration',name(T))
e=decl('thm',T)['type']
chain=[e]
while 'app' in expr(e):
    a=expr(e)['app']
    f=expr(a['fn'])['app']
    assert describe(f['fn'])=='And'
    e=a['arg'];chain.append(e)
assert chain==[15578680,15578679,15578678,15578677,15578676]
print('Follow four right-hand And projections',chain)
r=expr(e)['const']['name']
assert r==619213 and name(r)=='RiemannHypothesis'
print('Root name',name(r),'at index',r)
print('Distinct from',name(634549),'at index',634549)
body=decl('def',r)['value']
formula=describe(body)
assert 'riemannZeta' in formula and 'Complex.re' in formula
print('Body expression',body)
print(formula)
print('Claim only. Source proof and downstream arguments not checked here.')
