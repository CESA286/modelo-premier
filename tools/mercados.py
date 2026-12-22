"""Historial por mercado: ejecuta tools/mercados.js (el modelo repetido semana a semana, solo con partidos anteriores) y lo resume."""
import csv, json, math, os, subprocess, tempfile
import equipos

FAM = [('tg', 'Tiros por equipo', ['th', 'ta']), ('res', 'Quién gana', ['1', '2']), ('so', 'Tiros a puerta por equipo', ['sh', 'sa']),
       ('eg', 'Goles por equipo', ['gh', 'ga']), ('ce', 'Córners por equipo', ['ch', 'ca']), ('tt', 'Total de tiros', ['t']),
       ('ke', 'Tarjetas por equipo', ['kh', 'ka']), ('kt', 'Total de tarjetas', ['k']), ('bt', 'Ambos anotan', ['b']),
       ('gt', 'Total de goles', ['g']), ('st', 'Total de tiros a puerta', ['s']), ('ct', 'Total de córners', ['c']), ('em', 'Empate', ['X'])]

def fam(n):
    base = n.rstrip('0123456789.') or n
    for k, _, l in FAM:
        if base in l: return k

def ll(p, y):
    p = min(max(p, 1e-4), 1 - 1e-4)
    return -math.log(p if y else 1 - p)

def resumen(L):
    b = sum(y for _, y in L) / len(L)
    f = [(p, y) if p >= .5 else (1 - p, 1 - y) for p, y in L]
    def tramo(a, c):
        q = [z for z in f if a <= z[0] < c]
        return [len(q), round(sum(z[0] for z in q) / len(q), 3), round(sum(z[1] for z in q) / len(q), 3)] if q else [0, 0, 0]
    return b, sum(ll(p, y) for p, y in L), sum(ll(b, y) for _, y in L), [tramo(.5, .6), tramo(.6, .7), tramo(.7, .8), tramo(.8, 1.01)]

def dinero(W):
    """Una unidad por cada selección en la que probabilidad x cuota de cierre supera 1; y error de Brier frente a las casas."""
    G = {'res': [[], [], []], 'gt': [[], [], []]}
    for w in W:
        o = w['o']; e = {n: (p, y) for n, p, y in w['e']}
        if len(o) < 5 or not all(x and x > 1 for x in o): continue
        s = sum(1 / x for x in o[:3]); g = G['res']; tr = [e[c] for c in ('1', 'X', '2')]
        g[1].append(sum((p - y) ** 2 for p, y in tr)); g[2].append(sum((1 / x / s - y) ** 2 for x, (_, y) in zip(o, tr)))
        g[0] += [x - 1 if y else -1 for x, (p, y) in zip(o, tr) if p * x > 1]
        p, y = e['g2.5']; g = G['gt']; q = (1 / o[3]) / (1 / o[3] + 1 / o[4]); g[1].append((p - y) ** 2); g[2].append((q - y) ** 2)
        g[0] += [x - 1 if v else -1 for x, a, v in ((o[3], p, y), (o[4], 1 - p, 1 - y)) if a * x > 1]
    out = {}
    for k, (L, a, b) in G.items():
        n = len(L); m = sum(L) / n if n else 0; se = math.sqrt(sum((x - m) ** 2 for x in L)) / n if n else 0
        out[k] = {'n': n, 'ok': sum(x > 0 for x in L), 'u': round(sum(L), 2), 'r': round(100 * m, 1), 'e': round(196 * se, 1), 'bm': round(sum(a) / len(a), 4), 'bk': round(sum(b) / len(b), 4)}
    return out

def registro(app, viejo):
    """Añade al registro los pronósticos de los partidos que aún no empiezan. Lo ya guardado no se toca."""
    import datetime
    N = json.loads(subprocess.run(['node', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mercados.js'), app, os.devnull, 'registro'], capture_output=True, check=True, timeout=200).stdout)
    ahora = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'); R = {}
    for r in viejo: R.setdefault((r['h'], r['a'], r['c']), r)
    for r in N:
        k = (r['h'], r['a'], r['c'])
        if r['t'] > ahora and k not in R: r['g'] = ahora; R[k] = r
    return sorted(R.values(), key=lambda r: (r['t'], r['h'], r['c']))

def datos(app, cache):
    xg = []
    for r in csv.DictReader(open(os.path.join(cache, 'E0_2627.csv'), encoding='utf-8-sig')):
        if not r.get('FTHG'): continue
        d, m, y = r['Date'].split('/')
        xg.append(['%s-%s-%s' % (y if len(y) == 4 else '20' + y, m, d), equipos.FD[r['HomeTeam']], equipos.FD[r['AwayTeam']], int(r['FTHG']), int(r['FTAG']), equipos.num(r.get('HxG')), equipos.num(r.get('AxG'))])
    with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as t: json.dump(xg, t)
    W = json.loads(subprocess.run(['node', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mercados.js'), app, t.name], capture_output=True, check=True, timeout=400).stdout)
    os.unlink(t.name)
    if len(W) < 200: raise ValueError('muy pocos partidos evaluados')
    lin = {}
    for w in W:
        for n, p, y in w['e']: lin.setdefault(n, []).append((p, y))
    out = {}
    for k, nom, _ in FAM:
        ns = [n for n in lin if fam(n) == k]; A = B = 0; T = []; LS = []
        for n in ns:
            b, a_, b_, t = resumen(lin[n]); A += a_; B += b_; T.append(t); LS.append([n, round(b, 3), round(100 * (1 - a_ / b_), 1)])
        tr = []
        for i in range(4):
            c = sum(t[i][0] for t in T); tr.append([c] + [round(sum(t[i][0] * t[i][j] for t in T) / c, 3) if c else 0 for j in (1, 2)])
        out[k] = {'n': nom, 's': round(100 * (1 - A / B), 1), 't': tr, 'l': LS}
    return {'m': dinero(W), 'n': len(W), 'd': W[0]['d'], 'a': W[-1]['d'], 'f': out}
