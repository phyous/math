"""Additional statement checks on Sutherland's challenge export.
Run python3 clauses.py challenge.ndjson next to trace.py. Read-only.
"""
import runpy,sys
from pathlib import Path
from functools import cache
ctx=runpy.run_path(str(Path(__file__).with_name('trace.py')))
expr,name,decl,buf=[ctx[k] for k in ['expr','name','decl','buf']]
@cache
def head(i):
    e=expr(i)
    while 'app' in e:
        i=e['app']['fn'];e=expr(i)
    if 'const' in e:return name(e['const']['name'])
    for t in ['lam','forallE','letE','proj','lit','sort','bvar']:
        if t in e:return t
    raise ValueError(e)
def parts(i,path=''):
    if head(i)=='And':
        a=expr(i)['app']
        b=expr(a['fn'])['app']
        yield from parts(b['arg'],path+'L')
        yield from parts(a['arg'],path+'R')
    else:yield path,i
@cache
def children(i):
    e=expr(i)
    if any(k in e for k in ['sort','bvar','lit','natVal','strVal','const']):return ()
    if 'app' in e:return tuple(e['app'][k] for k in ['fn','arg'])
    for k in ['lam','forallE','letE']:
        if k in e:return tuple(e[k][a] for a in ['type','value','body'] if a in e[k])
    if 'proj' in e:return (e['proj']['struct'],)
    raise ValueError(e)
def leaves(i):
    seen=set();stack=[i]
    while stack:
        n=stack.pop()
        if n in seen:continue
        seen.add(n)
        row=expr(n)
        if 'const' in row:
            c=row['const']['name']; yield name(c),c
        stack.extend(children(n))
def constr(i):
    d=ctx['line'](buf.find(('"induct":'+str(i)+',').encode()))['inductive']['ctors'][0]
    assert d['induct']==i
    j=d['type'];tails=[]
    while 'forallE' in expr(j):
        row=expr(j)['forallE'];tails.append((name(row['name']),row['type']))
        j=row['body']
    assert len(tails)==d['numFields']+d['numParams']
    return dict(tails[d['numParams']:])
assert __debug__
def check(i,*targets):
    d=dict(leaves(i))
    for t in targets:assert t in d,(i,t)
    print('   expression',i,'references',', '.join(t+' ['+str(d[t])+']' for t in targets))
    return d
def field(i,prop,*targets):
    j=constr(i)[prop]
    print('  field',name(i)+'.'+prop)
    return check(j,*targets)
@cache
def definition(i):return decl('def',i)['value']
def select(T,title,path):
    assert name(T)=='Results.'+title
    j=decl('thm',T)['type']
    z=dict(parts(j))[path]
    print('\n'+name(T),'type',j,'at',path,'expression',z)
    return z
def flat(i):
    args=[]
    while 'app' in expr(i):
        args.append(expr(i)['app']['arg']);i=expr(i)['app']['fn']
    return i,list(reversed(args))
def exact(i,s):
    assert head(i)==s,(i,s,head(i))
    return expr(flat(i)[0])['const']['name']
def report():
    ag='MainClauses.ArithmeticGeometry.'
    cong=ag+'Congruence.'
    lc='LocalCorrespondence.'
    print('\nL and R mean left and right conjuncts in the theorem type.')
    print('Checking syntax in the independently exported statement only.')
    # Verify an actual existential, then require its application to precisely
    # match the fourth binders in the three conditional claims below.
    j=select(501902,'words','RL')
    k=exact(j,lc+'LLC')
    a=dict(parts(definition(k)))['RRL']
    types=[]
    for nm in ['ArtinMapFamily','EpsilonFactorFunction','Rec']:
        assert head(a)=='Exists'
        c,t=flat(a)[1]
        assert head(c)==lc+nm
        types.append(c)
        assert expr(t)['lam']['type']==c
        a=expr(t)['lam']['body']
    assert head(a)==lc+'IsLocalLanglandsData'
    assert [expr(j)['bvar'] for j in flat(a)[1]]==[2,1,0]
    print('  LLC.RRL has three existential quantifiers over',', '.join(map(head,types)))
    print('  Final predicate',ctx['describe'](a))
    selected=[(582155,'ramanujan_selberg','L','',ag+'Model.Ramanujan'),
              (619222,'riemann_hypothesis_standard_and_pairs','L','L',ag+'Model.GrandRiemann'),
              (654320,'riemann_hypothesis_automorphic_and_sato_tate','RRR','L',ag+'Field.SatoTate')]
    for T,title,p,tail,s in selected:
        i=select(T,title,p)
        for c in types:
            assert expr(i)['forallE']['type']==c
            i=expr(i)['forallE']['body']
        assert ctx['describe'](expr(i)['forallE']['type'])==ctx['describe'](a)
        for _ in range(4):i=expr(i)['forallE']['body']
        j=dict(parts(i))[tail]
        ident=exact(j,s)
        print('  Same three types and predicate, then a number field. Conclusion',ctx['describe'](j))
        if ident==534556:
            check(definition(ident),'AutomorphicRepresentation.Rep.HasSatakeParameters')
        if ident==582194:
            check(definition(ident),ag+'Model.Riemann')
        if ident==654001:
            st='FontaineMazurTheory.SatoTate.'
            law=check(definition(ident),'ReciprocityAllWeights.EtaleCohomologyOfVarieties.IsCohomology',st+'Law')
            field(law[st+'Law'],'equidistributed',st+'AreFrobeniusClasses',st+'IsEquidistributed',st+'IsMaximalCompact')
    for p,s in [('RLL','GrandRiemannIsobaric'),('RLRL','GrandRiemannCuspidal'),('RLRR','GrandRiemannPairs')]:
        j=select(619222,'riemann_hypothesis_standard_and_pairs',p)
        k=exact(j,ag+s)
        print(' ',name(k))
        words=check(definition(k),ag+'Riemann')
        if p=='RLRR':
            check(definition(k),ag+'tensorParameterFinite',ag+'tensorParameterReal',ag+'tensorParameterComplex')
            field(words[ag+'Riemann'],'equation',ag+'IsEntireCompletedLFunction','Complex.re')
    j=select(582155,'ramanujan_selberg','RRRRR')
    k=exact(j,cong+'SelbergBoundClassicalForms')
    d=check(definition(k),cong+'Hyperbolic',cong+'Rational',cong+'Hecke')
    field(d[cong+'Hyperbolic'],'real',cong+'AtLeast',cong+'IsMaass')
    classical='GeneralLinearForms.MainStatements₂.Classical2.'
    hecke=field(d[cong+'Hecke'],'representation',cong+'IsEigenform',cong+'Attached',classical+'two','Norm.norm','Real.instOne')
    check(definition(hecke[classical+'two']),'Polynomial.roots','Polynomial.X','Polynomial.C')
    field(d[cong+'Rational'],'forms',cong+'IsMaassForm',cong+'IsForm',cong+'family',cong+'hecke',classical+'hecke',classical+'Kind.maass')
    T=642693;title='eigenvalue_one_quarter_implies_artin'
    j=select(T,title,'RRRRRRL')
    k=exact(j,cong+'EigenvalueOneQuarterClassicalForms')
    d=check(definition(k),cong+'Quarter',cong+'Rational')
    qa=field(d[cong+'Quarter'],'artin',cong+'IsArtinOf',cong+'IsEigenform',cong+'quarter')
    field(qa[cong+'IsArtinOf'],'finite','Set.Finite')
    field(qa[cong+'IsArtinOf'],'irreducible','FiniteCoverTheory.Statement.IsIrreducible')
    field(qa[cong+'IsArtinOf'],'unramified','GeneralLinearForms.MainStatements₂.HasPolynomial')
    j=select(T,title,'RRRRRRR')
    k=exact(j,cong+'Conductor')
    check(definition(k),cong+'HasFactors',cong+'IsArtinOf')
    j=select(695952,'p_curvature_theorem','RRRL')
    k=exact(j,'GrothendieckKatz.GrothendieckOnLine')
    check(definition(k),'GrothendieckKatz.higherMatrix','Subalgebra.FG','Nat.Prime','PowerSeries.derivative','IsAlgebraic')
    print('\nStatement paths matched. No verification of proofs, of the classical interpretation of every term, or of the applications.')
if __name__=='__main__':report()
