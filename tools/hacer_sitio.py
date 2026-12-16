#!/usr/bin/env python3
"""Convierte el HTML de la app (artifact de Claude) en la página del sitio de GitHub Pages.

Uso: python3 tools/hacer_sitio.py app.html index.html
- Quita el envoltorio del servidor de artifacts si lo trae.
- Añade lo necesario para instalarla como app (manifest, íconos, pantalla completa en iPhone).
- Escudos: si existe escudos/<CÓDIGO>.png (p. ej. escudos/ARS.png), la app lo muestra encima del escudo
  genérico; si no existe, se queda el escudo genérico con los colores del equipo.
"""
import sys

src, dst = sys.argv[1], sys.argv[2]
h = open(src, encoding='utf-8').read()
i = h.find('<!DOCTYPE html>')
if i < 0:
    raise SystemExit('No parece la app: falta <!DOCTYPE html>')
h = h[i:]
if h.rstrip().endswith('</body></html>') and h.count('</body>') > 1:
    h = h[:h.rindex('\n</body></html>')]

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
.cw img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;background:var(--panel,#161b22);border-radius:3px}</style>
'''
OLD_VP = '<meta name="viewport" content="width=device-width, initial-scale=1">'
if OLD_VP in h:
    h = h.replace(OLD_VP, '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">', 1)
if 'rel="manifest"' not in h:
    h = h.replace('</title>', '</title>\n' + HEAD, 1)

# escudo propio opcional (escudos/XXX.png) encima del genérico
OLD = "function crest(t,s){"
NEW = ("function crest(t,s){return '<span class=\"cw\">'+crest0(t,s)+'<img src=\"escudos/'+t+'.png\" alt=\"\" "
       "onerror=\"this.remove()\"></span>'}\nfunction crest0(t,s){")
if OLD in h and 'function crest0(' not in h:
    h = h.replace(OLD, NEW, 1)

open(dst, 'w', encoding='utf-8').write(h)
print('OK ->', dst, len(h) // 1024, 'KB')
