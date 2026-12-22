#!/usr/bin/env python3
"""Relación entre goles, tiros a puerta, tiros, córners y tarjetas dentro de un mismo partido (para «Mi boleto»).
Uso: python3 tools/correlaciones.py salida_de_mercados.json  → matriz 10x10 (local y visitante de cada uno).
Muestrea las normales latentes compatibles con lo que pasó (Gibbs) y promedia su correlación."""
import json, sys
import numpy as np
from scipy.stats import norm
def ajustar(W, it=500, seed=1):
    rng = np.random.default_rng(seed); n = len(W); lo = np.zeros((n, 10)); hi = np.ones((n, 10))
    for i, w in enumerate(W):
        for k, v in enumerate(w['z']):
            if v: lo[i, k], hi[i, k] = v
    lo = np.clip(lo, 0, 1 - 1e-6); hi = np.clip(np.maximum(hi, lo + 1e-6), 1e-6, 1)
    A, B = norm.ppf(lo), norm.ppf(hi); Z = norm.ppf(np.clip((lo + hi) / 2, 1e-5, 1 - 1e-5)); R = np.eye(10); acc = np.zeros((10, 10)); m = 0
    for t in range(it):
        Q = np.linalg.inv(R)
        for k in range(10):
            o = [j for j in range(10) if j != k]; mu = -(Z[:, o] @ Q[k, o]) / Q[k, k]; sd = Q[k, k] ** -.5
            a, b = norm.cdf((A[:, k] - mu) / sd), norm.cdf((B[:, k] - mu) / sd)
            Z[:, k] = mu + sd * norm.ppf(np.clip(a + rng.random(n) * (b - a), 1e-9, 1 - 1e-9))
        S = np.corrcoef(Z.T); R = .98 * S + .02 * np.eye(10)
        if t >= it // 3: acc += S; m += 1
    return acc / m
if __name__ == '__main__':
    R = ajustar(json.load(open(sys.argv[1])))
    print(json.dumps([[round(float(x), 3) for x in r] for r in R], separators=(',', ':')))
