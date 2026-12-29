#!/usr/bin/env python3
"""Resumen de una jornada terminada: compara registro.json (lo guardado antes de cada partido) con los resultados de ESPN.
Uso: python3 tools/resumen.py [--horas 24]   → el resumen de la jornada cuyo último partido terminó en esas horas, o NADA
     python3 tools/resumen.py --liga laliga  → otra liga (por defecto, premier)
     python3 tools/resumen.py --jornada 18   → el de esa jornada. No gasta créditos ni cambia ningún archivo."""
import argparse, datetime as D, json, os, re, subprocess, sys, time
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
import ligas
from polymarket import eq as eq0
LG = ligas.cfg('premier'); eq = lambda s: eq0(s, LG['nom'])
B = 'https://site.api.espn.com/apis/site/v2/sports/soccer/eng.1/'
NB = {}
def pide(u):
    for _ in range(3):
        try: return json.loads(subprocess.run(['curl', '-sS', '--compressed', '-m', '30', B + u], capture_output=True).stdout)
        except Exception: time.sleep(2)
    raise SystemExit('ERROR: ESPN no respondió')
def stats(i):
    d = pide('summary?event=%s' % i); c = d['header']['competitions'][0]['competitors']; q = {}
    for b in d.get('boxscore', {}).get('teams', []): q[b['team']['id']] = {s['name']: s.get('displayValue') for s in b.get('statistics', [])}
    t = {x['homeAway']: q.get(x['team']['id'], {}) for x in c}
    g = lambda n: [float(t[s][n]) if t[s].get(n) not in (None, '') else None for s in ('home', 'away')]
    return {'t': g('totalShots'), 's': g('shotsOnTarget'), 'c': g('wonCorners')}
def cumple(c, v):
    if v is None or v[0] is None: return None
    x, y = v; m = re.match(r'([THA])([ou])([\d.]+)$', c)
    if m:
        n = {'T': x + y, 'H': x, 'A': y}[m[1]]; return n > float(m[3]) if m[2] == 'o' else n < float(m[3])
    return {'1': x > y, 'X': x == y, '2': x < y, '1X': x >= y, 'X2': x <= y}[c]
def dice(h, a, n):
    c = n[1:]; m = re.match(r'([HA])([ou])([\d.]+)$', c); un = {'t': 'tiros', 's': 'tiros a puerta', 'c': 'córners', 'g': 'goles'}[n[0]]
    if m: return '%s, %s de %s %s' % (NB[h if m[1] == 'H' else a], 'más' if m[2] == 'o' else 'menos', m[3], un)
    return {'1': 'Gana ' + NB[h], '2': 'Gana ' + NB[a], '1X': NB[h] + ' gana o empata', 'X2': NB[a] + ' gana o empata'}[c]
def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--horas', type=float, default=24); ap.add_argument('--jornada', type=int); ap.add_argument('--liga', default='premier'); o = ap.parse_args()
    global LG, B; LG = ligas.cfg(o.liga); B = B.replace('eng.1', LG['espn']); NB.update(LG['nb']); DIR = os.path.join(AQ, '..', LG['sub'])
    R = json.load(open(os.path.join(DIR, 'registro.json'), encoding='utf-8'))
    m = re.search(r'\nvar REG=(\[.*?\]);\n', open(os.path.join(DIR, 'index.html'), encoding='utf-8').read()); v = {(r['h'], r['a'], r['c'], r.get('tp')) for r in R}
    R += [r for r in (json.loads(m.group(1)) if m else []) if (r['h'], r['a'], r['c'], r.get('tp')) not in v]; ya = D.datetime.now(D.timezone.utc); T = lambda s: D.datetime.fromisoformat(s.replace('Z', '+00:00'))
    P = {}
    for r in sorted((r for r in R if not r.get('tp')), key=lambda r: r['c']): P.setdefault((r['h'], r['a']), []).append(r)
    dias = sorted({T(C[-1]['t']).strftime('%Y%m%d') for C in P.values() if T(C[-1]['t']) < ya}); G = {}; F = {}
    for d in dias:
        for e in pide('scoreboard?dates=' + d).get('events', []):
            c = {x['homeAway']: x for x in e['competitions'][0]['competitors']}; k = (eq(c['home']['team']['displayName']), eq(c['away']['team']['displayName'])); s = e['status']['type']
            F[k] = (e['id'], T(e['date']), s.get('name', ''))
            if s.get('completed') and 'POSTPONED' not in s.get('name', ''): G[k] = [int(c['home']['score']), int(c['away']['score'])]
    J = {}
    for k, C in P.items(): J.setdefault(C[-1]['j'], []).append(k)
    if o.jornada: j = o.jornada
    else:
        j = None
        for n, L in J.items():
            falta = [k for k in L if k not in G and 'POSTPONED' not in F.get(k, ('', 0, ''))[2]]; fin = [F[k][1] + D.timedelta(hours=2) for k in L if k in G]
            if len(L) >= 5 and not falta and fin and ya - D.timedelta(hours=o.horas) < max(fin) <= ya + D.timedelta(minutes=30): j = n
        if j is None: print('NADA'); return
    L = [k for k in J[j] if k in G]; n = len(L)
    if not n: print('NADA'); return
    ok = cs = nc = 0; vo = [0, 0]; vb = [0, 0]; vs = [0, 0]; mal = []; bien = []
    for k in L:
        r = [c for c in P[k] if T(c['c'].replace(' ', 'T') + ':00-06:00') < F[k][1]][-1:] or [P[k][-1]]; r = r[0]; x, y = G[k]; res = 0 if x > y else 1 if x == y else 2; p = r['p']
        f = max(range(3), key=lambda i: p[i]); ok += f == res; (bien if f == res else mal).append((p[f], k, f, x, y))
        if r['o'][0]: nc += 1; cs += min(range(3), key=lambda i: r['o'][i]) == res
        for v, q, s, mi in ((vo, p[3], x + y > 2, LG['ver']['o']), (vb, p[4], x > 0 and y > 0, LG['ver']['b'])):
            if max(q, 1 - q) >= mi: v[1] += 1; v[0] += (q >= .5) == s
        pm = [z for z in R if z.get('tp') == 'pm' and (z['h'], z['a']) == k]
        if pm and 'gTo1.5' in pm[-1]['q'] and 'gTo3.5' in pm[-1]['q']:
            a, b = pm[-1]['q']['gTo1.5'][0], 1 - pm[-1]['q']['gTo3.5'][0]
            if a >= .795 or b >= .695: vs[1] += 1; vs[0] += x + y > 1 if a >= .795 and (b < .695 or a - .8 > b - .7) else x + y < 4
    nom = lambda k, x, y: '%s %d-%d %s' % (NB[k[0]], x, y, NB[k[1]]); de = lambda v: '%d de %d' % tuple(v) if v[1] else 'sin veredictos'
    print('JORNADA %d (%d partidos jugados%s)' % (j, n, '' if n == len(J[j]) else ', %d aplazados' % (len(J[j]) - n)))
    print('Quién gana: %d de %d%s' % (ok, n, '; las casas, %d de %d' % (cs, nc) if nc else ''))
    print('Más o menos de 2.5: %s | Ambos anotan: %s | Línea segura: %s' % (de(vo), de(vb), de(vs)))
    lm = [r for r in R if r.get('tp') == 'lm' and r['j'] == j]
    if lm:
        S = {}; a = t = 0; fa = []
        for h, w, c, p in lm[-1]['L']:
            if (h, w) not in G: continue
            v = G[(h, w)] if c[0] == 'g' else S.setdefault((h, w), None) or S.__setitem__((h, w), stats(F[(h, w)][0])) or S[(h, w)]
            z = cumple(c[1:], v if c[0] == 'g' else v[c[0]])
            if z is None: continue
            t += 1; a += z
            if not z: fa.append(dice(h, w, c))
        print('Lo mejor (70%% o más): %d de %d%s' % (a, t, '. Fallaron: ' + '; '.join(fa) if fa else ''))
    else: print('Lo mejor: no se guardó la lista de esta jornada')
    if bien: b = max(bien); print('El acierto más claro: %s (le daba %d%%)' % (nom(b[1], b[3], b[4]), round(100 * b[0])))
    if mal: b = max(mal); print('La sorpresa: %s (le daba %d%% a %s)' % (nom(b[1], b[3], b[4]), round(100 * b[0]), 'el empate' if b[2] == 1 else NB[b[1][0 if b[2] == 0 else 1]]))
    U = {'x': [0, 0, 0.0], 'o': [0, 0, 0.0]}
    for k, C in P.items():
        if k not in G: continue
        x, y = G[k]; s = [x > y, x == y, x < y, x + y > 2, x + y < 3]
        for q, m in (('x', 1.05), ('o', 1)):
            for i in range(5):
                for r in C:
                    p = r['p'][i] if i < 4 else 1 - r['p'][3]; c = r[q][i]
                    if c and c > 1 and p * c > m: U[q][0] += 1; U[q][1] += s[i]; U[q][2] += c - 1 if s[i] else -1; break
    print('Registro acumulado, 1 unidad por jugada: con la mejor cuota %d de %d y %+.1f unidades; con la promedio %d de %d y %+.1f' % (U['x'][1], U['x'][0], U['x'][2], U['o'][1], U['o'][0], U['o'][2]))
if __name__ == '__main__': main()
