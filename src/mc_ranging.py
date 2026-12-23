# PREREG A19: ranging witnesses against mirroring and relays (synthetic, GPU, torch). Not VeReMi.
# A receiving witness measures its distance to the antenna that actually radiated the packet, by two-way ToF,
# with Gaussian error sigma; a relay adds c*Delta of extra apparent distance.
# Witness reported positions carry GNSS error sigma_pos per axis, and so does the honest sender's claim.
# Test: flag when at least f+1 receivers have |measured - |y_rep - phat|| > 4 * sqrt(sigma^2 + 2 sigma_pos^2).
import math, json, sys, time, torch
dev = 'cuda'; torch.manual_seed(20261223)
R = 250.0; SPOS = 1.5; FS = (0, 1, 2)

def witnesses(B, geom, n_rx, L):
    """Poisson witnesses around the origin. urban: 2-D field, disk of radius L; highway: 15 m strip, |x| <= L.
    The density is set so that the mean number of receivers within R of the origin is n_rx."""
    if geom == 'urban':
        lam = n_rx / (math.pi * R * R); mean = lam * math.pi * L * L
    else:
        lam = n_rx / (2 * R * 15.0); mean = lam * 2 * L * 15.0
    M = int(mean + 8 * math.sqrt(mean) + 10)
    n = torch.poisson(torch.full((B,), mean, device=dev)).clamp(max=M)
    mask = torch.arange(M, device=dev)[None, :] < n[:, None]
    if geom == 'urban':
        rad = L * torch.sqrt(torch.rand(B, M, device=dev)); th = 2 * math.pi * torch.rand(B, M, device=dev)
        wx, wy = rad * torch.cos(th), rad * torch.sin(th)
    else:
        wx = (2 * torch.rand(B, M, device=dev) - 1) * L; wy = (torch.rand(B, M, device=dev) - 0.5) * 15.0
    return wx, wy, mask

def flags(B, geom, n_rx, sigma, attack, par):
    """Returns the number of flagged receivers per trial. The true radiating antenna is at a = (ax, ay).
    The claimed position phat is (px, py) before GNSS error."""
    L = R + 400.0
    wx, wy, mask = witnesses(B, geom, n_rx, L)
    if attack == 'honest':
        ax, ay, px, py, extra = 0.0, 0.0, 0.0, 0.0, 0.0
    elif attack == 'mirror':          # true lateral position -h/2, claimed +h/2 (mirrored across the road axis)
        h = par; ax, ay, px, py, extra = 0.0, -h / 2, 0.0, h / 2, 0.0
    elif attack == 'relay':           # relay radiates at phat = origin with extra apparent distance cD
        ax, ay, px, py, extra = 0.0, 0.0, 0.0, 0.0, par
    rec = (torch.hypot(wx - ax, wy - ay) <= R) & mask
    meas = torch.hypot(wx - ax, wy - ay) + extra + sigma * torch.randn_like(wx)
    rx_rep = wx + SPOS * torch.randn_like(wx); ry_rep = wy + SPOS * torch.randn_like(wy)
    phx = px + SPOS * torch.randn(B, 1, device=dev); phy = py + SPOS * torch.randn(B, 1, device=dev)
    exp_d = torch.hypot(rx_rep - phx, ry_rep - phy)
    thr = 4 * math.sqrt(sigma ** 2 + 2 * SPOS ** 2)
    bad = (torch.abs(meas - exp_d) > thr) & rec
    return bad.sum(1), rec.sum(1)

T = int(sys.argv[1]) if len(sys.argv) > 1 else 1_000_000
B = 200_000; out = []; t0 = time.time()
cells = []
for geom in ('urban', 'highway'):
    for n_rx in (2.2, 3.3, 10.0, 57.0):
        for sigma in (0.5, 1.0, 2.0, 5.0):
            cells.append((geom, n_rx, sigma, 'honest', 0.0))
            for h in (3.0, 5.0, 10.0, 20.0): cells.append((geom, n_rx, sigma, 'mirror', h))
            for cd in (3.0, 15.0, 30.0, 150.0): cells.append((geom, n_rx, sigma, 'relay', cd))
for (geom, n_rx, sigma, att, par) in cells:
    cnt = torch.zeros(len(FS), dtype=torch.float64, device=dev); nrx = 0.0; zero = 0.0; done = 0
    while done < T:
        b = min(B, T - done); bad, nr = flags(b, geom, n_rx, sigma, att, par)
        for i, f in enumerate(FS): cnt[i] += (bad >= f + 1).double().sum()
        nrx += float(nr.double().sum()); zero += float((nr == 0).double().sum()); done += b
    for i, f in enumerate(FS):
        out.append(dict(geom=geom, n_rx=n_rx, sigma=sigma, attack=att, par=par, f=f, trials=T,
                        flag_rate=float(cnt[i] / T), mean_receivers=nrx / T, p_no_receiver=zero / T))
    print(json.dumps(out[-2]), flush=True)
json.dump(out, open('mc_ranging.json', 'w'), indent=1)
print('A19 DONE', round(time.time() - t0), 's')
