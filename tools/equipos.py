#!/usr/bin/env python3
"""Datos de la sección Equipos: estadísticas por partido (ESPN), jugadores (Fantasy + ESPN) y calendario de todas las competiciones (ESPN).

datos(cache) usa los archivos que ya descargó la actualización del modelo (cache/), así las cifras llegan hasta los mismos
partidos que el modelo, y solo pide a ESPN los calendarios y las plantillas. No usa The Odds API.
"""
import csv, glob, io, json, os, re, subprocess, unicodedata
from concurrent.futures import ThreadPoolExecutor

E2C = {'MAN': 'MUN', 'MNC': 'MCI'}
B = 'https://site.api.espn.com/apis/site/v2/sports/soccer/'
FD = {'Arsenal': 'ARS', 'Aston Villa': 'AVL', 'Bournemouth': 'BOU', 'Brentford': 'BRE', 'Brighton': 'BHA', 'Burnley': 'BUR', 'Chelsea': 'CHE', 'Coventry': 'COV',
      'Crystal Palace': 'CRY', 'Everton': 'EVE', 'Fulham': 'FUL', 'Hull': 'HUL', 'Ipswich': 'IPS', 'Leeds': 'LEE', 'Leicester': 'LEI', 'Liverpool': 'LIV', 'Man City': 'MCI',
      'Man United': 'MUN', 'Newcastle': 'NEW', "Nott'm Forest": 'NFO', 'Southampton': 'SOU', 'Sunderland': 'SUN', 'Tottenham': 'TOT', 'West Ham': 'WHU', 'Wolves': 'WOL'}
# orden de las estadísticas de equipo en cada partido (lo usa diseno/equipos.js)
TS = ['possessionPct', 'totalShots', 'shotsOnTarget', 'blockedShots', 'wonCorners', 'offsides', 'accuratePasses', 'totalPasses', 'accurateCrosses', 'totalCrosses',
      'accurateLongBalls', 'totalLongBalls', 'effectiveTackles', 'totalTackles', 'interceptions', 'totalClearance', 'saves', 'foulsCommitted', 'yellowCards', 'redCards']
LIGAS = {'Premier League': 'Premier', 'English Premier League': 'Premier', 'UEFA Champions League': 'Champions', 'UEFA Europa League': 'Europa League',
         'UEFA Conference League': 'Conference', 'UEFA Europa Conference League': 'Conference', 'Carabao Cup': 'Carabao Cup', 'English Carabao Cup': 'Carabao Cup',
         'English FA Cup': 'FA Cup', 'FA Cup': 'FA Cup', 'English FA Community Shield': 'Community Shield', 'FA Community Shield': 'Community Shield', 'UEFA Super Cup': 'Supercopa de Europa'}


def get(u):
    for _ in range(2):
        try:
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


def datos(cache):
    boot = json.load(open(os.path.join(cache, 'bootstrap.json')))
    cod = {t['id']: t['short_name'] for t in boot['teams']}
    fpl = {}
    for p in boot['elements']:
        fpl.setdefault(cod[p['team']], []).append(p)
    M = {t: emparejar(l) for t, l in fpl.items()}
    # ---------- partidos ----------
    xg, ht = {}, {}
    for r in csv.DictReader(io.StringIO(open(os.path.join(cache, 'E0_2627.csv'), encoding='utf-8-sig').read())):
        if r.get('HomeTeam') in FD:
            k = (FD[r['HomeTeam']], FD[r['AwayTeam']]); xg[k] = [num(r.get('HxG')), num(r.get('AxG'))]; ht[k] = [num(r.get('HTHG')), num(r.get('HTAG'))]
    part, jug = [], {}
    for f in glob.glob(os.path.join(cache, 'espn', '[0-9]*.json')):
        try:
            d = json.load(open(f)); c = d['header']['competitions'][0]
        except Exception:
            continue
        if not c['status']['type'].get('completed'):
            continue
        S = {x['homeAway']: x for x in c['competitors']}
        k = tuple(E2C.get(S[s]['team']['abbreviation'], S[s]['team']['abbreviation']) for s in ('home', 'away'))
        if k not in ht and os.environ.get('SOLO_CSV', '1') == '1':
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
    for t in ((get(B + 'eng.1/teams').get('sports') or [{}])[0].get('leagues') or [{}])[0].get('teams', []):
        t = t['team']; eq[E2C.get(t['abbreviation'], t['abbreviation'])] = t['id']
    if len(eq) < 20:
        raise RuntimeError('ESPN no devolvió los 20 equipos')
    with ThreadPoolExecutor(6) as ex:
        A = dict(zip(eq, ex.map(lambda i: (get(B + f'all/teams/{i}/schedule'), get(B + f'all/teams/{i}/schedule?fixture=true'), get(B + f'eng.1/teams/{i}/roster')), eq.values())))
    cal, bio, sin = {}, {}, []
    for t, (a, b, ro) in A.items():
        L, vis = [], set()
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
            L.append([e['date'], lg, oc if eq.get(oc) == o['team']['id'] else o['team'].get('displayName'), 1 if loc else 0, sc(y) if fin else None, sc(o) if fin else None,
                      [pen(y), pen(o)] if fin and pen(y) is not None else None, 0 if e.get('timeValid') is False else 1] +
                     ([] if eq.get(oc) == o['team']['id'] else [next((x['href'] for x in o['team'].get('logos') or [] if str(x.get('href')).startswith('https://a.espncdn.com/')), '')]))
        cal[t] = sorted(L)
        for p in ro.get('athletes') or []:
            e = M[t](p.get('fullName') or '') if t in M else None
            if e:
                bio[e['id']] = [p.get('citizenship') or '', p.get('jersey') or '', round(p['height'] * 2.54) if p.get('height') else None]
    if sum(map(len, cal.values())) < 300:
        raise RuntimeError('calendarios incompletos')
    # ---------- jugadores ----------
    J = {}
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
