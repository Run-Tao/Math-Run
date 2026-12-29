"""Crosschecks exact rational pair table and mode 0 against prior phase results."""
import argparse,csv,json
from pathlib import Path
from fractions import Fraction
import mpmath as mp
import run
p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=Path('.'));p.add_argument('--phase',type=Path,required=True);a=p.parse_args()
out=list(csv.DictReader((a.output/'spectrum.csv').open()))
groups={(int(r['N']),float(r['D']),int(r['K'])):r for r in out}
results={}
for d,name in [(1.3,'angular_cardinal_wide.csv'),(.5,'angular_cardinal_check.csv')]:
    old=list(csv.DictReader((a.phase/name).open()))
    e1=[];e2=[]
    for r in old:
        t=groups[int(r['N']),d,int(r['corrected'])]
        e1.append(abs(float(t['Z0'])-float(r['full_zeros'])))
        e2.append(abs(float(t['H0'])-float(r['single_minus_continuum'])))
    results[name]={'rows':len(old),'max_Z0_abs_difference':max(e1),'max_H0_abs_difference':max(e2)}
mp.mp.dps=60
pair=list(csv.DictReader((a.output/'prime_power_pairs.csv').open()))
errs=[];allr=[];allq=[]
for n in (30,38,40,196,220,366,376):
    R=[mp.mpf(0)]*4;G=R.copy();Q=R.copy()
    for row in (r for r in pair if int(r['N'])==n):
        m,k,em,ek,pm,pk,mult=(int(row[x]) for x in ('m','n','exponent_m','exponent_n','base_m','base_n','multiplicity'))
        assert m+k==n and pm**em==m and pk**ek==k
        assert all(not any(d%v==0 for v in range(2,int(d**.5)+1)) for d in (pm,pk))
        for j in run.MODES:
            coeff=Fraction(row['P'+str(j)]);assert abs(coeff)<=1 and coeff==run.exactP(Fraction(m,n),j)
            weight=mp.mpf(coeff.numerator)/coeff.denominator*mp.log(pm)*mp.log(pk)*mult
            R[j]+=weight
            if em==ek==1:G[j]+=weight
            else:Q[j]+=weight
    t=groups[n,1.3,1]
    errs.extend(float(abs(x-mp.mpf(t[key+str(j)]))) for key,vec in (('R',R),('strict_Q',Q),('G',G)) for j,x in enumerate(vec))
    allr.append(dict(N=n,**{f'G{j}':str(x) for j,x in enumerate(G)},**{f'Q{j}':str(x) for j,x in enumerate(Q)}))
results['max_60digit_pair_reconstruction_error']=max(errs);results['max_quadrature_norm_change']=max(float(r['quaderr_max']) for r in out)
run.write(a.output/'selected_exact_weights.csv',allr)
print(json.dumps(results,indent=2))
