#!/usr/bin/env python3
"""Convierte el HTML de la app (artifact de Claude) en la página del sitio de GitHub Pages.

Uso: python3 tools/hacer_sitio.py app.html index.html            (Premier)
     python3 tools/hacer_sitio.py app.html laliga/index.html laliga  (LaLiga: página, registro y escudos en su carpeta)
- Quita el envoltorio del servidor de artifacts si lo trae.
- Añade lo necesario para instalarla como app (manifest, íconos, pantalla completa en iPhone).
- Escudos: toma de ESPN (la misma fuente de alineaciones del modelo) la URL del escudo de cada equipo y los
  muestra enlazados desde allí (no se copian al repositorio). Botón «Escudos» en la cabecera para apagarlos;
  apagados, o si una imagen no carga, se ve el escudo genérico con los colores del equipo.
  Si ESPN no responde, se usan las URL guardadas en escudos.json.
"""
import json, os, subprocess, sys

src, dst = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ligas
LG = ligas.cfg(sys.argv[3] if len(sys.argv) > 3 else 'premier')
casa = os.path.join(here, LG['sub'])   # carpeta de la liga: su página, registro y escudos
raiz = '../' if LG['sub'] else ''
h = open(src, encoding='utf-8').read()
i = h.find('<!DOCTYPE html>')
if i < 0:
    raise SystemExit('No parece la app: falta <!DOCTYPE html>')
h = h[i:]
if h.rstrip().endswith('</body></html>') and h.count('</body>') > 1:
    h = h[:h.rindex('\n</body></html>')]

# ---------- URL de escudos (ESPN) ----------
E2C = LG['e2c']
cache = os.path.join(casa, 'escudos.json')
logos, dark, tcol = {}, {}, {}
try:
    out = subprocess.run(['curl', '-sS', '--compressed', '-m', '30', '--fail', '-A', 'Mozilla/5.0',
                          'https://site.api.espn.com/apis/site/v2/sports/soccer/' + LG['espn'] + '/teams'],
                         capture_output=True, check=True).stdout
    for t in json.loads(out)['sports'][0]['leagues'][0]['teams']:
        t = t['team']; href = ((t.get('logos') or [{}])[0]).get('href')
        code = E2C.get(t['abbreviation'], t['abbreviation'])
        if href and href.startswith('https://'):
            logos[code] = href
        for x in t.get('logos') or []:
            if 'dark' in (x.get('rel') or []) and x.get('href', '').startswith('https://'):
                dark[code] = x['href']
        if t.get('color'):
            tcol[code] = ['#' + t['color'][:6], '#' + (t.get('alternateColor') or 'ffffff')[:6]]
except Exception as ex:
    print('Aviso: no se pudieron leer los escudos de ESPN:', ex)
# logo de la liga (versión para fondo oscuro, como la cabecera)
try:
    out = subprocess.run(['curl', '-sS', '--compressed', '-m', '30', '--fail', '-A', 'Mozilla/5.0',
                          'https://site.api.espn.com/apis/site/v2/sports/soccer/' + LG['espn'] + '/scoreboard'],
                         capture_output=True, check=True).stdout
    for x in json.loads(out)['leagues'][0].get('logos', []):
        if 'dark' in (x.get('rel') or []) and x.get('href', '').startswith('https://'):
            logos['_LIGA'] = x['href']
        elif LG.get('logo_color') and str(x.get('href')).startswith('https://'):
            logos['_LIGAC'] = x['href']   # versión a color para fondo claro
except Exception as ex:
    print('Aviso: no se pudo leer el logo de la liga de ESPN:', ex)
old = json.load(open(cache)) if os.path.exists(cache) else {}
if 'claro' not in old:   # formato antiguo: solo escudos
    old = {'claro': old, 'oscuro': {}, 'colores': {}}
if logos:   # se conservan los de equipos que ya no están en la liga (históricos)
    old['claro'].update(logos); old['oscuro'].update(dark); old['colores'].update(tcol)
    json.dump(old, open(cache, 'w'), ensure_ascii=False, indent=1, sort_keys=True)
logos, dark, tcol = old['claro'], old['oscuro'], old['colores']

HEAD = '''<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icono-180.png">
<link rel="icon" type="image/png" href="icono-192.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Premier">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="theme-color" content="#0d1117">
<style>body{padding-top:env(safe-area-inset-top);padding-bottom:env(safe-area-inset-bottom)}
.cw{position:relative;display:inline-block;line-height:0;vertical-align:middle}
.cw img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain}
.cw.lg>svg{visibility:hidden}
#ligaLogo{width:100%;height:100%;object-fit:contain;padding:3px}
.mark.lg>svg{display:none}
#escBtn{margin-left:auto;align-self:center;font:600 12px/1 inherit;padding:8px 12px;border-radius:999px;border:1px solid var(--line,#2a323d);background:var(--panel2,#1c232d);color:var(--ink2,#9da7b3);cursor:pointer;min-height:32px}
#escBtn[aria-pressed=true]{color:var(--ink,#e6edf3);border-color:var(--acc,#4c8dff)}</style>
<script>var LOGOS=__LOGOS__,LOGOS_D=__DARK__,TCOL=__TCOL__,LOGO_ON=(function(){try{return localStorage.getItem('escudos')!=='0'}catch(e){return true}})();</script>
'''.replace('content="Premier"', 'content="' + LG['app'] + '"').replace('__LOGOS__', json.dumps(logos, separators=(',', ':'))).replace('__DARK__', json.dumps(dark, separators=(',', ':'))).replace('__TCOL__', json.dumps(tcol, separators=(',', ':')))
OLD_VP = '<meta name="viewport" content="width=device-width, initial-scale=1">'
if OLD_VP in h:
    h = h.replace(OLD_VP, '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">', 1)
if 'rel="manifest"' not in h:
    h = h.replace('</title>', '</title>\n' + HEAD, 1)

# escudo enlazado desde la fuente (si está encendido) sobre el genérico
OLD = "function crest(t,s){"
NEW = ("function crest(t,s){var dk=!(window.matchMedia&&matchMedia('(prefers-color-scheme: light)').matches);var u=LOGO_ON&&((dk&&LOGOS_D[t])||LOGOS[t]);if(!u)return crest0(t,s);"
       "return '<span class=\"cw lg\">'+crest0(t,s)+'<img src=\"'+u+'\" alt=\"\" loading=\"lazy\" referrerpolicy=\"no-referrer\" "
       "onerror=\"this.parentNode.classList.remove(\\'lg\\');this.remove()\"></span>'}\nfunction crest0(t,s){")
if OLD in h and 'function crest0(' not in h:
    h = h.replace(OLD, NEW, 1)

# barras 1·X·2 con los colores de cada equipo (dato de ESPN)
OLDM = "function mini(mk){return '<div class=\"mini\"><div class=\"c1\" style=\"flex:'+mk.H+'\">'"
NEWM = ("function tcPair(h,a){var A=TCOL[h],B=TCOL[a];if(!A||!B)return null;"
        "function lum(c){var n=parseInt(c.slice(1),16),r=(n>>16)/255,g=(n>>8&255)/255,b=(n&255)/255;return .2126*r+.7152*g+.0722*b}"
        "function rgb(c){var n=parseInt(c.slice(1),16);return [n>>16,n>>8&255,n&255]}"
        "function dist(x,y){var p=rgb(x),q=rgb(y);return Math.abs(p[0]-q[0])+Math.abs(p[1]-q[1])+Math.abs(p[2]-q[2])}"
        "var c1=A[0],c2=B[0];if(lum(c1)>.9||lum(c1)<.03)c1=A[1];if(lum(c2)>.9||lum(c2)<.03)c2=B[1];if(dist(c1,c2)<120)c2=(B[1]!==c2&&dist(c1,B[1])>=120)?B[1]:(lum(c1)>.5?'#1d2733':'#e9edf2');"
        "return [c1,c2,lum(c1)>.6?'#0d1117':'#fff',lum(c2)>.6?'#0d1117':'#fff']}\n"
        "function mini(mk,h,a){var tc=h&&a?tcPair(h,a):null;if(tc)return '<div class=\"mini\"><div style=\"flex:'+mk.H+';background:'+tc[0]+';color:'+tc[2]+'\">'+Math.round(mk.H*100)+'</div><div class=\"cx\" style=\"flex:'+mk.D+'\">'+Math.round(mk.D*100)+'</div><div style=\"flex:'+mk.A+';background:'+tc[1]+';color:'+tc[3]+'\">'+Math.round(mk.A*100)+'</div></div>';"
        "return '<div class=\"mini\"><div class=\"c1\" style=\"flex:'+mk.H+'\">'")
if OLDM in h and 'function tcPair(' not in h:
    h = h.replace(OLDM, NEWM, 1)
    h = h.replace("+mini(mk)+'</td><td>'+fmt(r.lh", "+mini(mk,f.h,f.a)+'</td><td>'+fmt(r.lh", 1)
    h = h.replace("mini({H:m[4][0],D:m[4][1],A:m[4][2]})", "mini({H:m[4][0],D:m[4][1],A:m[4][2]},m[0],m[1])", 1)

# botón para encender/apagar escudos en la cabecera
BTN = ('<button id="escBtn" type="button" aria-pressed="true" onclick="try{localStorage.setItem(\'escudos\',LOGO_ON?\'0\':\'1\')}catch(e){};location.reload()">Escudos</button>\n'
       '<script>(function(){var b=document.getElementById("escBtn");b.setAttribute("aria-pressed",LOGO_ON?"true":"false");'
       'b.textContent=LOGO_ON?"Escudos: sí":"Escudos: no"})()</script>\n')
MARK = '<div class="chips" id="sub"></div>'
if MARK in h and 'id="escBtn"' not in h:
    h = h.replace(MARK, MARK + '\n  ' + BTN, 1)

# logo de la liga en la cabecera (enlazado desde la fuente; se apaga con el mismo botón)
MK = '<div class="mark">'
if MK in h and 'id="ligaLogo"' not in h:
    h = h.replace(MK, MK + '<script>if(LOGO_ON&&LOGOS._LIGA)document.write(\'<img id="ligaLogo" src="\'+LOGOS._LIGA+\'" alt="' + LG['nl'] + '" referrerpolicy="no-referrer" onerror="this.parentNode.classList.remove(&quot;lg&quot;);this.remove()">\');'
                  'if(LOGO_ON&&LOGOS._LIGA)document.currentScript.parentNode.classList.add("lg")</script>', 1)

# ---------- diseño «La franja» (carpeta diseno/): cabecera y navegación propias, hoja de estilo y vistas nuevas ----------
def leer(n):
    return open(os.path.join(here, 'diseno', n), encoding='utf-8').read()
try:
    import hashlib
    a, b = h.index('<header class="top">'), h.index('</nav>') + 6
    fin = 'window.__PL={P:'
    if fin not in h:
        raise ValueError('no encuentro el final del código de la app')
    n = h[:a] + leer('cabecera.html').replace('Modelo Premier', 'Modelo ' + LG['app']).replace("'Premier League'", "'" + LG['nl'] + "'") + h[b:]
    v = hashlib.md5((leer('estilo.css') + leer('app.js') + leer('equipos.js') + leer('junta.js') + leer('boleto.js') + leer('mejor.js') + leer('analiza.js') + leer('sofa.js') + leer('poly.js') + leer('veredictos.js') + leer('registro.js')).encode()).hexdigest()[:8]
    k = n.rindex(fin)
    # datos de la sección Equipos; si no se pueden generar, se conservan los que ya tenía el sitio
    eq = None
    try:
        import equipos
        eq = json.dumps(equipos.datos(os.path.join(os.path.dirname(os.path.abspath(src)), 'cache'), LG, os.path.abspath(src)), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    except Exception as ex:
        print('Aviso: no se pudieron generar los datos de Equipos; se dejan los anteriores:', ex)
        if os.path.exists(dst):
            import re
            m = re.search(r'\nvar EQ=(.*?);\n', open(dst, encoding='utf-8').read())
            eq = m.group(1) if m else None
    # historial por mercado (repite el modelo semana a semana, unos 30 s); si falla, se conserva el anterior
    hm = None
    try:
        import mercados
        hm = json.dumps(mercados.datos(os.path.abspath(src), os.path.join(os.path.dirname(os.path.abspath(src)), 'cache'), LG), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    except Exception as ex:
        print('Aviso: no se pudo calcular el historial por mercado; se deja el anterior:', ex)
        if os.path.exists(dst):
            import re
            m = re.search(r'\nvar HM=(.*?);\n', open(dst, encoding='utf-8').read())
            hm = m.group(1) if m else None
    # registro real: pronóstico y cuota guardados antes de cada partido (en la página y en registro.json; se unen los dos)
    reg = []
    rj = os.path.join(casa, 'registro.json')
    if os.path.exists(rj):
        reg += json.load(open(rj, encoding='utf-8'))
    if os.path.exists(dst):
        import re
        m = re.search(r'\nvar REG=(\[.*?\]);\n', open(dst, encoding='utf-8').read())
        reg += json.loads(m.group(1)) if m else []
    # precios de Polymarket, solo como referencia: se leen una vez por cada actualización del modelo; si falla, quedan los anteriores
    pm = None
    if os.path.exists(dst):
        import re
        m = re.search(r'\nvar PM=(\{.*?\});\n', open(dst, encoding='utf-8').read())
        pm = json.loads(m.group(1)) if m else None
    try:
        import re
        upd = json.loads(re.search(r'var UPD=(\{.*?\});', open(src, encoding='utf-8').read()).group(1))['at']
        if not pm or pm['upd'] != upd:
            import polymarket
            pm = polymarket.datos(upd, LG)
            print('Polymarket:', len(pm['m']), 'partidos')
    except Exception as ex:
        print('Aviso: no se pudieron leer los precios de Polymarket; quedan los anteriores:', ex)
    try:
        import mercados
        reg = mercados.registro(os.path.abspath(src), reg, pm, LG)
        with open(rj, 'w', encoding='utf-8') as f:
            f.write('[\n' + ',\n'.join(json.dumps(r, ensure_ascii=False, separators=(',', ':')) for r in reg) + '\n]\n')
        print('Registro:', len(reg), 'pronósticos guardados')
    except Exception as ex:
        print('Aviso: no se pudieron guardar los pronósticos nuevos; se conserva el registro anterior:', ex)
    n = n[:k] + '\nvar LIGA=' + json.dumps(ligas.js(LG), ensure_ascii=False, separators=(',', ':')) + ';\nvar PM=' + json.dumps(pm, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + ';\nvar REG=' + json.dumps(reg, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + ';\nvar EQ=' + (eq or 'null') + ';\nvar HM=' + (hm or 'null') + ';\n' + leer('app.js').replace('/*EQUIPOS*/', leer('equipos.js')).replace('/*BOLETO*/', leer('junta.js') + leer('boleto.js') + leer('mejor.js') + leer('analiza.js') + leer('sofa.js') + leer('poly.js') + leer('veredictos.js') + leer('registro.js')) + n[k:]
    n = n.replace('>VALOR<', '>Paga más<')
    n = n.replace('</head>', '<link rel="preload" href="' + raiz + 'fuentes/sofia-sans.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="stylesheet" href="' + raiz + 'diseno/estilo.css?v=' + v + '">\n</head>', 1)
    n = n.replace('<html lang="es">', '<html lang="es" class="boot' + (' logoc' if LG.get('logo_color') else '') + '">', 1).replace('content="#0d1117"', 'content="#1f2124"', 1)
    h = n
except Exception as ex:
    print('Aviso: no se pudo aplicar el diseño nuevo; se deja el anterior:', ex)

open(dst, 'w', encoding='utf-8').write(h)
print('OK ->', dst, len(h) // 1024, 'KB ·', len(logos), 'escudos')
