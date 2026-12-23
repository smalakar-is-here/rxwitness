import numpy as np, math, sys
from multiprocessing import Pool
def tbl(lam):
    p=math.exp(-lam); c=p; cdf=[c]; k=0
    while k<63 and c<1-1e-15:
        k+=1; p*=lam/k; c+=p; cdf.append(c)
    cdf[k]=1.0; return np.array(cdf)
TH,TC=tbl(0.05),tbl(0.12)
def work(args):
    seed,n=args; g=np.random.Generator(np.random.PCG64(seed)); ge=np.zeros(6,np.int64); CH=10_000_000
    for _ in range(n//CH):
        t=np.searchsorted(TH,g.random(CH),'left')+np.searchsorted(TC,g.random(CH),'left')
        for f in range(6): ge[f]+=np.count_nonzero(t>=f+1)
    return ge
if __name__=='__main__':
    N=3_000_000_000; jobs=60; ss=np.random.SeedSequence(int(sys.argv[1])).spawn(jobs)
    with Pool(8) as p: res=p.map(work,[(s,N//jobs) for s in ss])
    tot=np.sum(res,axis=0)
    for f in range(6):
        ex=1-sum(math.exp(-0.17)*0.17**k/math.factorial(k) for k in range(f+1)); e=ex*N
        print(f"f={f} count={tot[f]} expected={e:.1f} z={(tot[f]-e)/math.sqrt(e*(1-ex)):.2f}")
