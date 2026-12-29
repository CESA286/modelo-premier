"""Historial por mercado: ejecuta tools/mercados.js (el modelo repetido semana a semana, solo con partidos anteriores) y lo resume."""
import csv, json, math, os, subprocess, tempfile
import equipos, ligas

def entorno(L):
    return {**os.environ, 'LIGA_JS': json.dumps(ligas.js(L))}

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

def veredictos(W):
    """Más o menos de 2.5 y ambos anotan: acierto del lado que elegía el modelo, el de decir siempre lo más común y el de los pronósticos de 60% o más. Y los de esta temporada, partido a partido."""
    out = {}
    for k, n in (('o', 'g2.5'), ('b', 'b')):
        L = [e[1:] for w in W for e in w['e'] if e[0] == n]; ok = lambda Q: sum((p >= .5) == (y == 1) for p, y in Q); F = [x for x in L if max(x[0], 1 - x[0]) >= .595]; s = sum(y for _, y in L)
        out[k] = [len(L), ok(L), max(s, len(L) - s), len(F), ok(F)]
    # línea más segura: más de 1.5 con 80% o más, o menos de 3.5 con 70% o más: [veces, aciertos, partidos, lo normal]
    for k, n, m in (('a', 'g1.5', .795), ('c', 'g3.5', .695)):
        L = [e[1:] if k == 'a' else [1 - e[1], 1 - e[2]] for w in W for e in w['e'] if e[0] == n]; F = [x for x in L if x[0] >= m]
        out[k] = [len(F), sum(x[1] for x in F), len(L), sum(x[1] for x in L)]
    ini = W[-1]['d'][:4] if W[-1]['d'][5:7] >= '07' else str(int(W[-1]['d'][:4]) - 1)
    out['p'] = {w['h'] + w['a']: [round(e[1], 3) for n in ('g2.5', 'b', 'g1.5', 'g3.5') for e in w['e'] if e[0] == n] for w in W if w['d'] >= ini + '-07'}
    return out

def mejores(W):
    """Prueba de «Lo mejor»: cada semana, las 10 selecciones con más distancia sobre lo normal que cumplen el mínimo (misma regla que diseno/mejor.js).
    Por filtro: '' todos, r quién gana, d doble oportunidad, g goles, c córners, t tiros, s tiros a puerta."""
    import datetime
    S = {}; B = {}
    for w in W:
        d = {n: (p, y) for n, p, y in w['f']}; e = {n: (p, y) for n, p, y in w['e']}
        L = [('r', 'r', n) + e[n] for n in ('1', '2')] + [('d', 'r', n, 1 - e[c][0], 1 - e[c][1]) for n, c in (('1X', '2'), ('X2', '1'))]
        for n, (p, y) in d.items(): L += [(n[0], n[:2], n + '+', p, y), (n[0], n[:2], n + '-', 1 - p, 1 - y)]
        for x in L: B.setdefault(x[2], []).append(x[4])
        S.setdefault((datetime.date.fromisoformat(w['d']) - datetime.date(2020, 1, 3)).days // 7, []).append(L)
    B = {n: sum(v) / len(v) for n, v in B.items()}; out = {}
    for f in ('', 'r', 'd', 'g', 'c', 't', 's'):
        out[f] = {}
        for mn in (60, 70, 80):
            A = []; ns = 0
            for ws in S.values():
                if len(ws) < 6: continue
                c = []; ns += 1
                for L in ws:
                    m = {}
                    for g, k, n, p, y in L:
                        if (not f or f == g) and p >= mn / 100 and p > B[n] and (k not in m or p - B[n] > m[k][0]): m[k] = (p - B[n], p, y)
                    c += sorted(m.values(), reverse=True)[:2]
                A += sorted(c, reverse=True)[:10]
            out[f][mn] = [ns, len(A), round(sum(a[1] for a in A) / len(A), 3), round(sum(a[2] for a in A) / len(A), 3)] if A else None
    return out

def registro(app, viejo, pm=None, L=None):
    """Añade al registro los pronósticos de los partidos que aún no empiezan. Lo ya guardado no se toca."""
    import datetime
    L = L or ligas.cfg('premier'); LG = L
    if pm:
        with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as tc: json.dump({k: list(x['q']) for k, x in pm['m'].items()}, tc)
    N = json.loads(subprocess.run(['node', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mercados.js'), app, os.devnull, 'registro'] + ([tc.name] if pm else []), capture_output=True, check=True, timeout=200, env=entorno(LG)).stdout)
    ahora = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'); R = {}
    for r in viejo: R.setdefault((r['h'], r['a'], r['c'], r.get('tp')), r)
    JOR = {}
    for r in N:
        mod = r.pop('m', {}); lin = r.pop('l', {}); JOR.setdefault(r['j'], []).append((r, lin)); k = (r['h'], r['a'], r['c'], None)
        x = pm and pm['m'].get(r['h'] + r['a'])
        if x and r['t'] > ahora and (r['h'], r['a'], pm['at'], 'pm') not in R:
            R[(r['h'], r['a'], pm['at'], 'pm')] = {'tp': 'pm', 'h': r['h'], 'a': r['a'], 'j': r['j'], 't': r['t'], 'c': pm['at'], 'q': {c: [mod[c]] + v for c, v in x['q'].items() if c in mod}, 'g': ahora}
        if r['t'] > ahora and k not in R: r['g'] = ahora; R[k] = r
    for j, L in JOR.items():  # las 10 de «Lo mejor» con 70% o más, si la jornada no ha empezado
        k = ('J%d' % j, '', L[0][0]['c'], 'lm')
        if k in R or len(L) < 5 or min(r['t'] for r, _ in L) <= ahora or any(x.get('j') == j and x['t'] <= ahora for x in R.values()): continue
        c = []
        for r, lin in L:
            m = {}
            for n, (p, b) in lin.items():
                g = 'r' if n[1:] in ('1', '2', '1X', 'X2') else n[:2]
                if p >= .7 and p > b and (g not in m or p - b > m[g][0]): m[g] = (p - b, p, r['h'], r['a'], n)
            c += sorted(m.values(), reverse=True)[:2]
        R[k] = {'tp': 'lm', 'h': k[0], 'a': '', 'j': j, 't': min(r['t'] for r, _ in L), 'c': k[2], 'L': [[x[2], x[3], x[4], x[1]] for x in sorted(c, reverse=True)[:10]], 'g': ahora}
    return sorted(R.values(), key=lambda r: (r['t'], r['h'], r['c'], r.get('tp') or ''))

def datos(app, cache, L=None):
    L = L or ligas.cfg('premier'); FD = L['fd']
    xg = []
    for r in csv.DictReader(open(os.path.join(cache, L['csv']), encoding='utf-8-sig')):
        if not r.get('FTHG'): continue
        d, m, y = r['Date'].split('/')
        xg.append(['%s-%s-%s' % (y if len(y) == 4 else '20' + y, m, d), FD[r['HomeTeam']], FD[r['AwayTeam']], int(r['FTHG']), int(r['FTAG']), equipos.num(r.get('HxG')), equipos.num(r.get('AxG'))])
    with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as t: json.dump(xg, t)
    W = json.loads(subprocess.run(['node', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mercados.js'), app, t.name], capture_output=True, check=True, timeout=400, env=entorno(L)).stdout)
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
    return {'v': veredictos(W), 'm': dinero(W), 'b': mejores(W), 'n': len(W), 'd': W[0]['d'], 'a': W[-1]['d'], 'f': out}
