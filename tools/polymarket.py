"""Precios públicos de Polymarket (solo lectura, sin clave ni costo): quién gana, goles, goles por equipo y córners, y el historial de quién gana.
Son una referencia: no entran en el modelo. Se guardan solo líneas con compra y venta a 6 centavos o menos."""
import datetime, json, re, subprocess, time
G = 'https://gamma-api.polymarket.com/events'
H = 'https://data-api.polymarket.com/v2/prices-history'
NOM = [('arsenal', 'ARS'), ('aston villa', 'AVL'), ('bournemouth', 'BOU'), ('brentford', 'BRE'), ('brighton', 'BHA'), ('chelsea', 'CHE'), ('coventry', 'COV'),
       ('crystal palace', 'CRY'), ('everton', 'EVE'), ('fulham', 'FUL'), ('hull', 'HUL'), ('ipswich', 'IPS'), ('leeds', 'LEE'), ('liverpool', 'LIV'),
       ('manchester city', 'MCI'), ('manchester united', 'MUN'), ('newcastle', 'NEW'), ('nottingham', 'NFO'), ('sunderland', 'SUN'), ('tottenham', 'TOT')]

def pide(u):
    r = subprocess.run(['curl', '-sS', '--compressed', '-m', '30', u], capture_output=True)
    return json.loads(r.stdout or b'null')

def eq(s):
    s = s.lower()
    for a, b in NOM:
        if a in s: return b

def precio(m):
    b, a = m.get('bestBid'), m.get('bestAsk')
    if b is None or a is None: return None
    b, a = float(b), float(a)
    return [round(b, 3), round(a, 3)] if 0 < b < a < 1 and a - b <= .0601 else None

def datos(upd):
    E = []
    for off in range(0, 1000, 50):
        x = pide('%s?tag_slug=epl&closed=false&limit=50&offset=%d' % (G, off))
        if not isinstance(x, list) or not x: break
        E += x; time.sleep(.2)
    hoy = datetime.datetime.now(datetime.timezone.utc); M = {}
    for e in E:
        q = re.match(r'epl-\w+-\w+-(\d{4}-\d\d-\d\d)(.*)$', e['slug']); t = e['title'].split(' - ')[0].split(' vs')
        if not q or len(t) != 2 or not 0 <= (datetime.date.fromisoformat(q.group(1)) - hoy.date()).days <= 16: continue
        h, a = eq(t[0]), eq(t[1])
        if not h or not a: continue
        x = M.setdefault(h + a, {'d': q.group(1), 'q': {}})
        for m in e['markets']:
            k = m.get('sportsMarketType'); p = precio(m); tx = m['question'].split(': ', 1)[-1]; l = re.search(r'O/U ([\d.]+)', tx); l = l.group(1) if l else None
            if k == 'moneyline':
                s = 'X' if 'draw' in (m.get('groupItemTitle') or m['question']).lower() else '1' if eq(m.get('groupItemTitle') or '') == h else '2' if eq(m.get('groupItemTitle') or '') == a else None
                if s:
                    if p: x['q']['g' + s] = p
                    x.setdefault('tk', {})[s] = json.loads(m['clobTokenIds'])[0]; x['v'] = x.get('v', 0) + round(float(m.get('volume') or 0)); x['s'] = e['slug']
                continue
            if not p or not l and k != 'both_teams_to_score': continue
            lado = {h: 'H', a: 'A'}.get(eq(tx.split(' O/U')[0]))
            c = {'totals': 'gTo' + (l or ''), 'both_teams_to_score': 'gBS', 'total_corners': 'cTo' + (l or ''),
                 'soccer_team_totals': lado and 'g' + lado + 'o' + (l or ''), 'soccer_team_total_corners': lado and 'c' + lado + 'o' + (l or '')}.get(k)
            if c: x['q'][c] = p
    out = {}
    for k, x in M.items():
        if len(x.get('tk', {})) != 3: continue
        S = {}
        for i, s in enumerate(('1', 'X', '2')):
            r = pide('%s?token_id=%s&interval=max&bucket_seconds=10800' % (H, x['tk'][s]))
            for z in (r or {}).get('data', []): S.setdefault(z['timestamp'] // 10800 * 180, [None] * 3)[i] = round(float(z['price']), 3)
            time.sleep(.1)
        ult = [None] * 3; h = []
        for t in sorted(S):
            ult = [v if v is not None else u for v, u in zip(S[t], ult)]
            if None not in ult and .94 <= sum(ult) <= 1.06: h.append([t] + ult)
        x['h'] = h; x['tk'] = [x['tk'][s] for s in ('1', 'X', '2')]; out[k] = x
    if not out: raise ValueError('Polymarket no devolvió partidos')
    return {'at': (hoy - datetime.timedelta(hours=6)).strftime('%Y-%m-%d %H:%M'), 'upd': upd, 'm': out}
