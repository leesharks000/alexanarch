"""EA-ES-TES-01 Experiment A precision simulation (planning only; no confirmatory data).
Model: logit p(open) = a_q + beta*target + u_i; a_q ~ N(logit(p0), sq), u_i ~ N(0, su).
Design: N readers x 8 trials, each trial a distinct question, card role randomized; Q question pairs.
Estimator: per-question target-minus-prop difference in means, equal question weights.
CI: pigeonhole (two-way) bootstrap over questions and readers with product weights, percentile 95%."""
import numpy as np, sys, itertools
rng = np.random.default_rng(20261227)
def logit(p): return np.log(p/(1-p))
def sim_once(Q, N, T, p0, sq, su, delta):
    a = rng.normal(logit(p0), sq, Q); u = rng.normal(0, su, N)
    # calibrate beta so the population mean difference ~ delta (approx via grid)
    q = np.array([rng.choice(Q, T, replace=False) for _ in range(N)]).ravel()
    i = np.repeat(np.arange(N), T); r = rng.integers(0, 2, N*T)
    return a, u, q, i, r
def beta_for(delta, p0, sq, su):
    if delta == 0: return 0.0
    z = rng.normal(size=(4000,)); w = rng.normal(size=(4000,))
    base = logit(p0) + sq*z + su*w
    lo, hi = 0.0, 3.0
    for _ in range(40):
        b = (lo+hi)/2; d = (1/(1+np.exp(-(base+b))) - 1/(1+np.exp(-base))).mean()
        lo, hi = (b, hi) if d < delta else (lo, b)
    return b
def est(y, q, r, wq, wi, i, Q):
    w = wq[q]*wi[i]
    num1 = np.bincount(q, w*y*r, Q); den1 = np.bincount(q, w*r, Q)
    num0 = np.bincount(q, w*y*(1-r), Q); den0 = np.bincount(q, w*(1-r), Q)
    ok = (den1 > 0) & (den0 > 0)
    d = num1[ok]/den1[ok] - num0[ok]/den0[ok]
    ww = np.bincount(q, wq[q], Q)[ok] > 0
    return d.mean()
def run(Q, N, T=8, p0=0.30, sq=0.8, su=0.8, delta=0.10, reps=150, B=300):
    b = beta_for(delta, p0, sq, su); half, cover_pos, within = [], 0, 0
    for _ in range(reps):
        a, u, q, i, r = sim_once(Q, N, T, p0, sq, su, delta)
        p = 1/(1+np.exp(-(a[q] + b*r + u[i]))); y = (rng.random(len(p)) < p).astype(float)
        ones_q, ones_i = np.ones(Q), np.ones(N)
        boots = []
        for _ in range(B):
            wq = np.bincount(rng.integers(0, Q, Q), minlength=Q).astype(float)
            wi = np.bincount(rng.integers(0, N, N), minlength=N).astype(float)
            boots.append(est(y, q, r, wq, wi, i, Q))
        lo, hi = np.percentile(boots, [2.5, 97.5]); half.append((hi-lo)/2)
        cover_pos += lo > 0; within += (lo > -0.05) and (hi < 0.05)
    return np.mean(half), cover_pos/reps, within/reps
for Q, N in [(60, 240), (40, 240), (60, 480), (60, 720)]:
    for delta in (0.10, 0.05, 0.0):
        h, pw, eq = run(Q, N, delta=delta)
        print(f"Q={Q:3d} N={N:4d} trials={N*8:5d} delta={delta:.2f}  mean CI half-width={h:.3f}  P(CI>0)={pw:.2f}  P(CI within +/-0.05)={eq:.2f}", flush=True)
