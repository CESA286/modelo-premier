#!/usr/bin/env python3
"""Datos de la sección Equipos: estadísticas por partido (ESPN), jugadores (Fantasy + ESPN) y calendario de todas las competiciones (ESPN).

datos(cache, liga, app) usa los archivos que ya descargó la actualización del modelo (cache/), así las cifras llegan hasta los mismos
partidos que el modelo, y solo pide a ESPN los calendarios, las plantillas y los partidos que falten en cache/. No usa The Odds API.
En las ligas sin Fantasy (LaLiga) los jugadores salen solo de ESPN: sin xG, entradas ni recuperaciones.
"""
import csv, glob, io, json, os, re, subprocess, time, unicodedata
from concurrent.futures import ThreadPoolExecutor

B = 'https://site.api.espn.com/apis/site/v2/sports/soccer/'
# orden de las estadísticas de equipo en cada partido (lo usa diseno/equipos.js)
TS = ['possessionPct', 'totalShots', 'shotsOnTarget', 'blockedShots', 'wonCorners', 'offsides', 'accuratePasses', 'totalPasses', 'accurateCrosses', 'totalCrosses',
      'accurateLongBalls', 'totalLongBalls', 'effectiveTackles', 'totalTackles', 'interceptions', 'totalClearance', 'saves', 'foulsCommitted', 'yellowCards', 'redCards']

def get(u):
    for i in range(4):
        try:
            if i: time.sleep(1.5 * i)
            return json.loads(subprocess.run(['curl', '-sS', '--compressed', '-m', '40', '--fail', '-A', 'Mozilla/5.0', u], capture_output=True, check=True).stdout)
        except Exception:
            pass
    return {}


def norm(s):
    for a, b in (('-', ' '), ('ß', 'ss'), ('ı', 'i'), ('ø', 'o'), ('Ø', 'O'), ('æ', 'ae'), ('đ', 'd'), ('ł', 'l'), ("'", '')):
        s = (s or '').replace(a, b)
    return re.sub(r'[^a-z ]', '', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()).strip()


def emparejar(lista):
    """lista: elementos del Fantasy de un equipo -> función nombre ESPN -> elemento."""
    def f(full):
        nf = norm(full); T = set(nf.split()); u = nf.split()[-1] if nf else ''
        for p in lista:
            if nf in (norm(p['first_name'] + ' ' + p['second_name']), norm(p['web_name']), norm(p.get('known_name'))):
                return p
        c = [p for p in lista if T and (T <= set(norm(p['first_name'] + ' ' + p['second_name']).split()))]
        if len(c) == 1:
            return c[0]
        c = [p for p in lista if u and u in set(norm(p['second_name'] + ' ' + p['web_name']).split())]
        if len(c) > 1:
            c = [p for p in c if norm(p['first_name'])[:1] == nf[:1]]
        if len(c) == 1:
            return c[0]
        c = [p for p in lista if len(T & set(norm(p['first_name'] + ' ' + p['second_name'] + ' ' + p['web_name']).split())) >= 2]
        return c[0] if len(c) == 1 else None
    return f


def num(v):
    try:
        x = float(v)
        return int(x) if x == int(x) else round(x, 2)
    except (TypeError, ValueError):
        return None


def minuto(t):
    m = re.match(r'(\d+)', t or ''); return int(m.group(1)) if m else None


def jugados(app):
    """Partidos de esta temporada que ya tiene el modelo."""
    s = open(app, encoding='utf-8').read(); M = json.JSONDecoder().raw_decode(s, re.search(r'\nvar MATCHES=', s).end())[0]; ini = re.search(r"START='([\d-]+)'", s).group(1)
    return {(m[1], m[2]): m[0] for m in M if m[0] >= ini}


def completar(cache, L, J):
    """Baja de ESPN los resúmenes de partidos del modelo que no estén (o estén sin terminar) en cache/espn."""
    os.makedirs(os.path.join(cache, 'espn'), exist_ok=True); ya = set()
    for f in glob.glob(os.path.join(cache, 'espn', '[0-9]*.json')):
        try:
            if json.load(open(f))['header']['competitions'][0]['status']['type'].get('completed'): ya.add(os.path.basename(f)[:-5])
        except Exception:
            pass
    fal = []
    for me in sorted({d[:7].replace('-', '') for d in J.values()}):
        for e in get(B + L['espn'] + '/scoreboard?limit=200&dates=' + me).get('events', []):
            t = {x['homeAway']: L['e2c'].get(x['team']['abbreviation'], x['team']['abbreviation']) for x in e['competitions'][0]['competitors']}
            if (t['home'], t['away']) in J and e['status']['type'].get('completed') and e['id'] not in ya: fal.append(e['id'])
    def baja(i):
        d = get(B + L['espn'] + '/summary?event=' + i)
        if d.get('header'): json.dump(d, open(os.path.join(cache, 'espn', i + '.json'), 'w'))
    with ThreadPoolExecutor(6) as ex: list(ex.map(baja, fal))
    if fal: print('ESPN: %d partidos descargados' % len(fal))


def datos(cache, L=None, app=None):
    import ligas
    L = L or ligas.cfg('premier'); E2C, FD, LIGAS, FAN = L['e2c'], L['fd'], L['comp'], L['fantasy']
    JG = jugados(app) if app and not FAN else None
    if JG: completar(cache, L, JG)
    boot = json.load(open(os.path.join(cache, 'bootstrap.json'))) if FAN else {'teams': [], 'elements': []}
    cod = {t['id']: t['short_name'] for t in boot['teams']}
    fpl = {}
    for p in boot['elements']:
        fpl.setdefault(cod[p['team']], []).append(p)
    M = {t: emparejar(l) for t, l in fpl.items()}
    # ---------- partidos ----------
    xg, ht = {}, {}
    for r in csv.DictReader(io.StringIO(open(os.path.join(cache, L['csv']), encoding='utf-8-sig').read())):
        if r.get('HomeTeam') in FD:
            k = (FD[r['HomeTeam']], FD[r['AwayTeam']]); xg[k] = [num(r.get('HxG')), num(r.get('AxG'))]; ht[k] = [num(r.get('HTHG')), num(r.get('HTAG'))]
    part, jug, sol = [], {}, {}
    for f in glob.glob(os.path.join(cache, 'espn', '[0-9]*.json')):
        try:
            d = json.load(open(f)); c = d['header']['competitions'][0]
        except Exception:
            continue
        if not c['status']['type'].get('completed'):
            continue
        S = {x['homeAway']: x for x in c['competitors']}
        k = tuple(E2C.get(S[s]['team']['abbreviation'], S[s]['team']['abbreviation']) for s in ('home', 'away'))
        if (k not in JG or c['date'] < min(JG.values())) if JG is not None else k not in ht and os.environ.get('SOLO_CSV', '1') == '1':
            continue   # todavía no está en los resultados del modelo
        ids = {S['home']['team']['id']: 0, S['away']['team']['id']: 1}
        st = [None, None]
        for t in (d.get('boxscore') or {}).get('teams', []):
            q = {s['name']: s.get('displayValue') for s in t.get('statistics', [])}
            if q and t['team']['id'] in ids:
                st[ids[t['team']['id']]] = [num(q.get(n)) for n in TS]
        gol = []
        for e in d.get('keyEvents') or []:
            ty = (e.get('type') or {}).get('type', '')
            if e.get('scoringPlay') or ty.startswith('goal') or ty in ('penalty---scored', 'own-goal'):
                m = re.match(r'(\d+)', (e.get('clock') or {}).get('displayValue', '')); ti = (e.get('team') or {}).get('id')
                if m and ti in ids and not e.get('shootout'):
                    gol.append([int(m.group(1)), ids[ti]])
        part.append([c['date'][:10], k[0], k[1], int(S['home']['score']), int(S['away']['score']), ht.get(k), xg.get(k), st[0], st[1], gol, (d.get('gameInfo') or {}).get('attendance') or None])
        for r in d.get('rosters', []):
            t = E2C.get(r['team']['abbreviation'], r['team']['abbreviation'])
            for p in r.get('roster', []):
                if not FAN:
                    if not (p.get('starter') or p.get('subbedIn')): continue
                    q = {s['name']: int(s.get('value') or 0) for s in p.get('stats', [])}; pl = p.get('plays') or []; a = p['athlete']; ab = (p.get('position') or {}).get('abbreviation', '')
                    cam = [minuto(x['clock']['displayValue']) for x in pl if x.get('substitution')]; roj = [minuto(x['clock']['displayValue']) for x in pl if x.get('redCard')]
                    if p.get('starter'): mn = min([90] + [m for m in cam + roj if m])
                    else:
                        en = cam[0] if cam and cam[0] else 75; mn = max(1, min([90] + [m for m in cam[1:] + roj if m]) - en) if en < 90 else 1
                    z = sol.setdefault((t, a['id']), {'n': a.get('shortName') or a['displayName'], 'f': a.get('fullName') or a['displayName'], 'no': p.get('jersey') or '', 'pos': 0, 'ult': '', 'v': [0] * 16, 'of': 0})
                    if ab and ab != 'SUB' and c['date'] > z['ult']: z['pos'] = 1 if ab == 'G' else 2 if ab in ('CD', 'CD-L', 'CD-R', 'LB', 'RB', 'SW', 'LWB', 'RWB', 'D') else 4 if ab in ('F', 'CF', 'CF-L', 'CF-R', 'LF', 'RF', 'ST') else 3; z['ult'] = c['date']
                    g = q.get; z['of'] += 'offsides' in q
                    for i, v in enumerate((1 if p.get('starter') else 0, 1, mn, g('totalGoals', 0), g('goalAssists', 0), g('totalShots', 0), g('shotsOnTarget', 0), g('foulsCommitted', 0), g('foulsSuffered', 0), g('offsides', 0),
                                           g('yellowCards', 0), g('redCards', 0), g('saves', 0), 1 if mn >= 60 and not g('goalsConceded', 0) else 0, g('goalsConceded', 0), 0)): z['v'][i] += v
                    continue
                if not (p.get('starter') or p.get('subbedIn')) or t not in M:
                    continue
                e = M[t](p['athlete'].get('fullName') or p['athlete'].get('displayName'))
                if not e:
                    continue
                q = {s['name']: s.get('value') or 0 for s in p.get('stats', [])}
                z = jug.setdefault(e['id'], [0] * 6)
                for i, n in enumerate(('totalShots', 'shotsOnTarget', 'foulsCommitted', 'foulsSuffered', 'offsides')):
                    z[i] += int(q.get(n, 0))
                z[5] += 1
    part.sort()
    # ---------- calendarios y plantillas ----------
    eq = {}
    for t in ((get(B + L['espn'] + '/teams').get('sports') or [{}])[0].get('leagues') or [{}])[0].get('teams', []):
        t = t['team']; eq[E2C.get(t['abbreviation'], t['abbreviation'])] = t['id']
    if len(eq) < len(L['nb']):
        raise RuntimeError('ESPN no devolvió todos los equipos')
    tem = '20' + L['csv'].split('_')[1][:2]   # sin la temporada, ESPN salta a la siguiente cuando el equipo tiene amistosos en enero
    pide3 = lambda i: (get(B + f'all/teams/{i}/schedule?season={tem}'), get(B + f'all/teams/{i}/schedule?fixture=true'), get(B + L['espn'] + f'/teams/{i}/roster'))
    with ThreadPoolExecutor(4) as ex:
        A = dict(zip(eq, ex.map(pide3, eq.values())))
    # a veces ESPN responde sin la mitad del calendario: se vuelve a pedir ese equipo
    de_liga = lambda x: len({e['id'] for q in x[:2] for e in q.get('events') or [] if LIGAS.get((e.get('league') or {}).get('name') or '') == L['n']})
    for t in eq:
        for _ in range(4):
            if de_liga(A[t]) >= 2 * (len(eq) - 1) - 1: break
            time.sleep(2); B2 = pide3(eq[t]); A[t] = tuple(n if len(n.get('events') or []) >= len(v.get('events') or []) and n else v for n, v in zip(B2, A[t]))
        else:
            print('Aviso: calendario incompleto de', t, de_liga(A[t]))
    cal, bio, sin = {}, {}, []
    for t, (a, b, ro) in A.items():
        LC, vis = [], set()
        for e in (a.get('events') or []) + (b.get('events') or []):
            lg = LIGAS.get((e.get('league') or {}).get('name') or '') or LIGAS.get((e.get('league') or {}).get('abbreviation') or '')
            if not lg or e['id'] in vis:
                continue
            vis.add(e['id']); c = e['competitions'][0]; S = {x['homeAway']: x for x in c['competitors']}
            if 'home' not in S or 'away' not in S:
                continue
            loc = S['home']['team']['id'] == eq[t]; o = S['away' if loc else 'home']; y = S['home' if loc else 'away']
            sc = lambda z: num((z.get('score') or {}).get('value') if isinstance(z.get('score'), dict) else z.get('score'))
            pen = lambda z: num((z.get('score') or {}).get('shootoutScore')) if isinstance(z.get('score'), dict) else None
            stt = c.get('status', {}).get('type', {}); fin = bool(stt.get('completed'))
            if not fin and stt.get('state') == 'post':
                continue
            oc = E2C.get(o['team'].get('abbreviation'), o['team'].get('abbreviation'))
            LC.append([e['date'], lg, oc if eq.get(oc) == o['team']['id'] else o['team'].get('displayName'), 1 if loc else 0, sc(y) if fin else None, sc(o) if fin else None,
                      [pen(y), pen(o)] if fin and pen(y) is not None else None, 0 if e.get('timeValid') is False else 1] +
                     ([] if eq.get(oc) == o['team']['id'] else [next((x['href'] for x in o['team'].get('logos') or [] if str(x.get('href')).startswith('https://a.espncdn.com/')), '')]))
        cal[t] = sorted(LC)
        for p in (ro.get('athletes') or []) if FAN else []:
            e = M[t](p.get('fullName') or '') if t in M else None
            if e:
                bio[e['id']] = [p.get('citizenship') or '', p.get('jersey') or '', round(p['height'] * 2.54) if p.get('height') else None]
    if sum(map(len, cal.values())) < 300:
        raise RuntimeError('calendarios incompletos')
    # ---------- jugadores ----------
    J = {}
    if not FAN:
        PZ = {'G': 1, 'D': 2, 'M': 3, 'F': 4}
        for t, (_, _, ro) in A.items():
            R = {p['id']: p for p in ro.get('athletes') or []}
            for i in list(R) + [i for (q, i) in sol if q == t and i not in R]:
                p = R.get(i) or {}; z = sol.get((t, i)); v = z['v'] if z else [0] * 16; pos = PZ.get((p.get('position') or {}).get('abbreviation')) or (z and z['pos']) or 3
                les = next((x for x in p.get('injuries') or [] if x), None); gk = pos == 1
                J.setdefault(t, []).append([p.get('shortName') or z['n'], p.get('fullName') or z['f'], pos, p.get('jersey') or (z or {}).get('no', ''), p.get('citizenship') or '', (p.get('dateOfBirth') or '')[:10],
                                            round(p['height'] * 2.54) if p.get('height') else None, v[0], v[1], v[2], v[3], v[4], None, None, v[5], v[6], v[7], v[8], v[9] if z and z['of'] else None, v[10], v[11], None,
                                            None, None, v[12] if gk else None, v[13] if gk else None, v[14] if gk else None, None, 'a' if i in R else 'u', None, '' if i in R else 'Ya no está en la plantilla'])
    for t, l in fpl.items():
        for p in l:
            if p['status'] == 'u' and not p['minutes']:
                continue
            z = jug.get(p['id']) or [None] * 5 + [0]; b = bio.get(p['id']) or ['', '', None]; full = (p.get('known_name') or p['first_name'] + ' ' + p['second_name']).strip()
            if p['minutes'] and not z[5]:
                sin.append(t + ' ' + full)
            J.setdefault(t, []).append([p['web_name'], full, p['element_type'], b[1], b[0], p.get('birth_date') or '', b[2], p['starts'], z[5], p['minutes'], p['goals_scored'], p['assists'],
                                        num(p['expected_goals']), num(p['expected_assists']), z[0], z[1], z[2], z[3], z[4], p['yellow_cards'], p['red_cards'], p.get('tackles'),
                                        p.get('clearances_blocks_interceptions'), p.get('recoveries'), p['saves'], p['clean_sheets'], p['goals_conceded'], p.get('penalties_order'),
                                        p['status'], p['chance_of_playing_next_round'], p['news']])
    for t in J:
        J[t].sort(key=lambda q: -q[9])
    print('Equipos:', len(part), 'partidos,', sum(map(len, J.values())), 'jugadores,', sum(map(len, cal.values())), 'fechas de calendario; sin emparejar:', len(sin), sin[:6])
    return {'P': part, 'J': J, 'C': cal}


if __name__ == '__main__':
    import sys
    json.dump(datos(sys.argv[1]), open(sys.argv[2], 'w'), ensure_ascii=False, separators=(',', ':'))
