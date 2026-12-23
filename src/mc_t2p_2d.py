# Monte Carlo check of the 2-D T2' crescent bound (GPU, torch).
# Claim: P[evade] <= 1 - (1 - P[Pois(lam*Ac) <= f])^2, where Ac = |B(x,r) \ B(phat,r)| = pi r^2 - lens(delta).
# N = min over r' in (0, Rmax] of the honest contradictions:
#   receivers (|y - x| <= r) with |y - phat| > r', plus non-receivers with |y - phat| <= r'.
# N(r') is piecewise constant and changes only at witness distances d_i.
# So r' = d_i, r' = d_i - eps, r' = Rmax and r' -> 0+ cover every value it takes.
import math, json, sys, time, torch
from scipy.stats import poisson
dev = 'cuda'
torch.manual_seed(20261222)

def lens(r, d):
    if d >= 2 * r:
        return 0.0
    return 2 * r * r * math.acos(d / (2 * r)) - d / 2 * math.sqrt(4 * r * r - d * d)

def run(lam, r, Rmax, delta, trials, fs=(0, 1, 2, 3), batch=200_000):
    L = max(Rmax, r + delta) + 1.0                      # witnesses beyond L never change N
    mean = lam * math.pi * L * L
    M = int(poisson.ppf(1 - 1e-12, mean)) + 5           # padded witness slots per trial
    ev = torch.zeros(len(fs), dtype=torch.float64, device=dev); done = 0
    while done < trials:
        B = min(batch, trials - done)
        n = torch.poisson(torch.full((B,), mean, device=dev))
        assert int(n.max()) <= M
        mask = torch.arange(M, device=dev)[None, :] < n[:, None]
        rad = L * torch.sqrt(torch.rand(B, M, device=dev))
        th = 2 * math.pi * torch.rand(B, M, device=dev)
        yx = delta + rad * torch.cos(th); yy = rad * torch.sin(th)   # centred on phat = (delta, 0); x = (0, 0)
        d = torch.where(mask, rad, torch.full_like(rad, float('inf')))
        rec = ((yx * yx + yy * yy) <= r * r) & mask
        d, idx = torch.sort(d, 1); rec = torch.gather(rec, 1, idx)
        inr = d <= Rmax                                   # r' = prefix boundary must lie in (0, Rmax]
        cr = torch.cumsum((rec & inr).int(), 1); cn = torch.cumsum((~rec & inr & torch.isfinite(d)).int(), 1)
        tot = rec.sum(1, keepdim=True).int()
        vals = torch.where(inr, tot - cr + cn, torch.full_like(cr, 1 << 30))
        N = torch.minimum(tot[:, 0], vals.min(1).values)  # prefix 0 is r' -> 0+
        for i, f in enumerate(fs):
            ev[i] += (N <= f).double().sum()
        done += B
    p = (ev / trials).cpu().numpy()
    Ac = math.pi * r * r - lens(r, delta); mu1 = lam * Ac
    out = []
    for i, f in enumerate(fs):
        se = math.sqrt(p[i] * (1 - p[i]) / trials)
        bound = 1 - (1 - poisson.cdf(f, mu1)) ** 2
        known = poisson.cdf(f, 2 * mu1)                  # known-power T2 value, for reference
        out.append(dict(lam=lam, r=r, Rmax=Rmax, delta=delta, f=f, trials=trials, evade=float(p[i]), se=se,
                        bound=bound, known_power=known, mu_crescent=mu1, holds=bool(p[i] - 3 * se <= bound)))
    return out

S = [(3e-5, 250, 350, 75), (3e-5, 250, 350, 25), (3e-5, 250, 350, 150), (3e-5, 250, 250, 75),
     (1e-4, 250, 350, 50), (3e-5, 250, 1000, 600), (3e-4, 100, 150, 20)]
T = int(sys.argv[1]) if len(sys.argv) > 1 else 10_000_000
res = []; t0 = time.time()
for s in S:
    o = run(*s, T); res += o
    for x in o:
        print(json.dumps(x), flush=True)
    print(f'# setting {s} done {time.time() - t0:.0f}s', flush=True)
json.dump(res, open('mc_t2p_2d.json', 'w'), indent=1)
print('ALL_HOLD', all(x['holds'] for x in res))
