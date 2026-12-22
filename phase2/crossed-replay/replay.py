"""Post hoc replay. Run with Python 3 and NumPy. No training, downloads or new labels."""
from pathlib import Path
from hashlib import sha256
from collections import defaultdict,Counter
import csv
import numpy as np
here=Path(__file__).resolve().parent
def read(name):
    with (here/name).open(encoding='utf-8-sig') as f: return list(csv.DictReader(f))
def write(name,rows):
    with (here/name).open('w',newline='',encoding='utf8') as f:
        w=csv.DictWriter(f,fieldnames=rows[0])
        w.writeheader()
        w.writerows(rows)
for line in (here/'inputs.sha256').read_text().splitlines():
    h,f=line.split()
    assert sha256((here/f).read_bytes()).hexdigest()==h
cases={}
for line in (here/'materials.txt').read_text().splitlines():
    c,text=line.split('|')
    cases[sha256(text.encode()).hexdigest()[:16]]=(c,text)
rows=read('control_predictions.csv')
keys=['dateFirst','NLI']
dates=['2019-07-21','2019-07-22','2021-07-21','2021-07-22','2022-01-01']
levels=[800,1000,1001,1600]
assert len(cases)==60 and len(rows)==1200
assert {(r['id'],r['date'],int(r['mgkg'])) for r in rows}=={(i,t,z) for i in cases for t in dates for z in levels}
groups=defaultdict(list)
for r in rows:
    t,z,c=r['date'],int(r['mgkg']),cases[r['id']][0]
    a='P' if z<=1000 else 'F'
    transition=t in dates[1:3]
    target=('N' if t==dates[0] else a) if not transition else {'O':a,'M':'N','U':'R'}[c]
    assert r['gold']==target and int(r['invariant'])==int(not transition)
    if transition: groups[r['id']].append(r)
    else: assert all(r[k]==target and all(int(r[k+str(b)]) for b in range(60,101,10)) for k in keys)
ids=list(cases)
gold=np.array([cases[i][0] for i in ids])
scores=[]; actions=[]
for k in keys:
    s=[]; y=[]
    for i in ids:
        g=groups[i]
        assert len(g)==8 and len({r[k+'Score'] for r in g})==1
        s.append(float(g[0][k+'Score']))
        c='M' if g[0][k]=='N' else 'O'
        assert all(r[k]==('N' if c=='M' else 'P' if int(r['mgkg'])<=1000 else 'F') for r in g)
        y.append(c)
    assert len(set(s))==60
    scores.append(np.array(s)); actions.append(np.array(y))
def effects(hh,hn,nh,nn):
    return {'net':hh-nn,'selection':((hh-nh)+(hn-nn))/2,'action':((hh-hn)+(nh-nn))/2,'interaction':hh-hn-nh+nn}
rng=np.random.default_rng(25155731)
# Preserve the stipulated 20/20/20 composition. Rerank each paired sample.
draw=np.hstack([rng.choice(np.flatnonzero(gold==c),size=(10000,20),replace=True) for c in 'OMU'])
ranked=[np.take_along_axis(draw,np.argsort(-s[draw],axis=1,kind='stable'),axis=1) for s in scores]
matrix=[];boot=[];composition=[];audit=[];stress=[];controls=[]
for b in range(60,101,10):
    n=(b-60)*12//8
    masks=[np.argsort(np.argsort(-s))<n for s in scores]
    for j,k in enumerate(keys):
        assert all(int(r[k+str(b)])==int(masks[j][u]) for u,i in enumerate(ids) for r in groups[i])
    pairs=[(j,k) for j in range(2) for k in range(2)]
    observed=[int(8*np.sum(masks[j] & (actions[k]!=gold))) for j,k in pairs]
    direct=[sum(int(r[keys[j]+str(b)])*(r[keys[k]]!=r['gold']) for r in rows) for j,k in pairs]
    assert observed==direct
    eff=effects(*observed)
    matrix.append(dict(coverage=b,selected_transition=8*n,**dict(zip(['HH','HN','NH','NN'],observed)),**eff))
    transition_rows=[r for r in rows if r['invariant']=='0']
    for sel in ['uniform','lexicon','BM25','dateFirst','NLI']:
        levels_by_score=defaultdict(list)
        for r in transition_rows:
            levels_by_score[0 if sel=='uniform' else float(r[sel+'Score'])].append(r)
        for act in keys:
            remaining=n*8
            expected=0
            for score in sorted(levels_by_score,reverse=True):
                g=levels_by_score[score]
                slots=min(remaining,len(g))
                expected+=slots*sum(r[act]!=r['gold'] for r in g)/len(g)
                remaining-=slots
            raw='' if sel=='uniform' else sum(int(r[sel+str(b)])*(r[act]!=r['gold']) for r in transition_rows)
            if sel in keys: assert raw==expected
            controls.append(dict(coverage=b,selector=sel,action=act,archived_ties=raw,mean_uniform_ties=round(expected,4)))
    sim=[8*(actions[k]!=gold)[ranked[j][:,:n]].sum(axis=1) for j,k in pairs]
    for label,x in effects(*sim).items():
        lo,hi=np.percentile(x,[2.5,97.5])
        boot.append(dict(coverage=b,component=label,count=eff[label],lo=lo,hi=hi))
    for j,k in enumerate(keys):
        for c in 'OMU':
            ix=gold==c
            m=int(sum(masks[j]&ix)); bad=int(sum(ix&(actions[j]!=gold)))
            composition.append(dict(coverage=b,method=k,reference=c,selected_descriptions=m,
                observed_errors=int(8*sum(ix&masks[j]&(actions[j]!=gold))),all_wrong_descriptions=bad,
                expected_uniform_within_class=round(8*m*bad/sum(ix),3)))
    if b!=80: continue
    for u,i in enumerate(ids):
        def delta(c):
            return 8*(int(masks[0][u] and actions[0][u]!=c)-int(masks[1][u] and actions[1][u]!=c))
        audit.append(dict(id=i,text=cases[i][1],stipulated=gold[u],H_select=int(masks[0][u]),N_select=int(masks[1][u]),
          H_forced=actions[0][u],N_forced=actions[1][u],observed_delta=delta(gold[u]),**{'delta_if_'+c:delta(c) for c in 'OMU'}))
    for mode in ['any','only_to_U','only_from_U']:
        gains=[]
        for a in audit:
            opts=[a['observed_delta']]+[a['delta_if_'+c] for c in 'OMU' if mode=='any' or (mode=='only_to_U' and c=='U') or (mode=='only_from_U' and a['stipulated']=='U')]
            gains.append(a['observed_delta']-min(opts))
        for m in range(61):
            stress.append(dict(mode=mode,max_changes=m,min_net=eff['net']-sum(sorted(gains,reverse=True)[:m])))
write('crossed.csv',matrix); write('resampling.csv',boot); write('composition.csv',composition)
write('item_audit.csv',audit);write('stress.csv',stress)
write('control_crosses.csv',controls)
print('All checks passed.',np.__version__)
