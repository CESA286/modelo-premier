# Modelo Premier League 2026-27

App web del modelo de probabilidades de la Premier League (Dixon-Coles + mercado), con cuotas, props y gráficas por jugador.

- `index.html`: la app. Se regenera en cada actualización (martes y viernes) a partir del modelo.
- `tools/hacer_sitio.py`: convierte el HTML del modelo en la página del sitio.
- `escudos.json`: URL de los escudos que da ESPN (se muestran enlazados desde ESPN; botón «Escudos» para apagarlos).
- `diseno/`: diseño «La franja» (estilo, cabecera y vistas). `hacer_sitio.py` lo aplica en cada actualización; si algo falla, deja el diseño anterior.
- `fuentes/`: Sofia Sans (licencia SIL OFL 1.1).
- `tools/equipos.py` y `diseno/equipos.js`: sección Equipos (calendario de todas las competiciones, estadísticas y jugadores; ESPN, Fantasy y football-data, sin gastar créditos).
- `diseno/boleto.js` y `diseno/junta.js`: «Mi boleto» (probabilidad y momio justo de un parlay; las selecciones del mismo partido usan la relación medida con `tools/correlaciones.py`) e «Histórico, Por mercado».
- `tools/mercados.py` y `tools/mercados.js`: repiten el modelo semana a semana para medir cada mercado. `hacer_sitio.py` lo ejecuta en cada actualización (unos 30 s, sin créditos); si falla, deja el historial anterior.
- `registro.json` y `diseno/registro.js`: «Registro real», el pronóstico y las cuotas guardados antes de cada partido. `hacer_sitio.py` añade filas en cada actualización y nunca cambia las anteriores; también van dentro de `index.html`, así que basta con subir ese archivo.
- `diseno/mejor.js`: «Lo mejor» de la jornada. La regla se prueba en cada actualización (`mejores` en `tools/mercados.py`).
- `tools/polymarket.py` y `diseno/poly.js`: precios públicos de Polymarket (sin clave ni costo) como referencia: gráfica de cada partido, líneas de goles y córners, y su parte en el Registro real. No entran en el modelo. Se leen una vez por actualización; el botón «Ver precio de ahora» los consulta desde el navegador.
- `diseno/veredictos.js`: veredicto de más o menos de 2.5 y ambos anotan, su registro y sus aciertos por jornada (`veredictos` en `tools/mercados.py`).
- `tools/resumen.py`: califica una jornada terminada con lo guardado en el registro (lo usa la tarea programada del resumen). El registro guarda también las 10 de «Lo mejor».
- Probado y descartado (28 dic 2026, 1,270 partidos de 2023 a 2026): descanso de 3 días o menos (tiros, a puerta, córners y goles) y adaptar el nivel de goles a la temporada. Ninguno mejoró fuera de muestra.
- Tiros por equipo (28 dic 2026): el modelo corrige lo que cada equipo tira y lo que le tiran frente a lo esperado en sus últimos partidos (`SHC` y `SHD` en `rebuild`, peso 0.9^k, encogido con 10). En 1,270 partidos de 2023 a 2026 mejoró las líneas de tiros en las 4 temporadas (Brier por equipo 0.1446 → 0.1428; total 0.2185 → 0.2155). No toca los demás mercados.
- «¿Le ganamos al cierre?» en Registro real: cuota guardada contra la justa del cierre (football-data, sin margen).

## Varias ligas

- La Premier está en la raíz (`/`), LaLiga en `laliga/`, la Serie A en `seriea/`, la Bundesliga en `bundesliga/` y la Ligue 1 en `ligue1/`. Comparten diseño (`diseno/`) y herramientas (`tools/`): un cambio de diseño vale para todas, pero hay que volver a generar cada página.
- `tools/ligas.py`: lo que cambia por liga (equipos, colores, competiciones, fuentes, relación entre mercados). La calibración del modelo va dentro del HTML de cada app.
- LaLiga: `python3 tools/hacer_sitio.py laliga.html laliga/index.html laliga`. Página, registro y escudos quedan en `laliga/`. Resumen de una jornada: `tools/resumen.py --liga laliga`.
- LaLiga no tiene Fantasy abierto: los jugadores salen de ESPN, sin xG, entradas, recuperaciones ni bajas. Tampoco hay árbitros.
- Calibración cruzada (29 dic 2026, 1,272 partidos de LaLiga y 1,270 de Premier desde 2023): usar en LaLiga la calibración de la Premier empeora un poco quién gana (log-loss 0.9520 → 0.9535) y tiros a puerta. La corrección nueva de tiros (`SHD`) no quedó demostrada en LaLiga y no se aplicó.
- Serie A: `python3 tools/hacer_sitio.py seriea.html seriea/index.html seriea`. Sin Fantasy, como LaLiga. Con la calibración de la Premier empeora quién gana (0.9615 → 0.9632), goles por equipo y córners. La corrección de tiros (`SHD`) mejoró en las 4 temporadas (log-loss 0.6051 → 0.6016) y se aplicó.
- Veredictos de 60% o más, de 2023 a 2026 (acierto y lo normal): más/menos de 2.5, Premier 66% de 463 (58%), LaLiga 68% de 536 (50%), Serie A 56% de 300 (51%); ambos anotan, Premier 64% de 306 (58%), LaLiga 63% de 243 (54%), Serie A 51% de 72 (50%). Por eso la Serie A no da veredicto en esos dos (`ver` en `tools/ligas.py`); la línea segura sí funciona en las tres.
- Bundesliga: `python3 tools/hacer_sitio.py bundesliga.html bundesliga/index.html bundesliga`. 18 equipos, sin Fantasy. En 998 partidos de 2023 a 2026: con la calibración de la Premier empeora quién gana (0.9646 → 0.9679) y más/menos de 2.5; la corrección de tiros (`SHD`) mejoró en las 4 temporadas (0.5961 → 0.5907) y se aplicó. Veredictos: goles 73% de 548 (lo normal, 63%), ambos anotan 69% de 475 (60%), más de 1.5 86% de 737 (83%), menos de 3.5 77% de 180 (57%).
- Ligue 1: `python3 tools/hacer_sitio.py ligue1.html ligue1/index.html ligue1`. 18 equipos, sin Fantasy. En 999 partidos de 2023 a 2026: la calibración de la Premier da casi lo mismo que la suya (quién gana 0.9803 → 0.9806); la corrección de tiros (`SHD`) mejoró en las 4 temporadas (0.6076 → 0.6031) y se aplicó. Veredictos: goles 68% de 236 (lo normal, 54%), ambos anotan 61% de 145 (55%), más de 1.5 82% de 374 (78%), menos de 3.5 75% de 479 (68%).

## Analizador y comparador

- `diseno/analiza.js`: pestaña «Analizar» del partido y «Analizador» / «Comparar tablas» / «Comparar equipos» en la sección Liga (antes «Tabla»). «Comparar tablas» es la tarjeta de la app (`cmpT1` / `pcmpT1`), solo se mueve de sitio. Goles, córners, tarjetas, tiros y faltas salen de `MATCHES` + `STATS0` (desde 2022-23); lo demás, de ESPN (`EQ`, solo esta temporada). Solo partidos de liga.
- `diseno/sofa.js`: en «Alineaciones», el widget oficial de Sofascore (gratis, para insertar). El usuario pega el enlace del partido; se guarda en `localStorage`. Solo se mira: no entra al modelo. Sofascore no ofrece API, así que no se leen sus datos.
- El historial va siempre junto a la probabilidad del modelo. Prueba en 1,139 partidos de Premier (2023-26, últimos 10 en casa del local y 10 fuera del visitante): error (Brier) historial 0.2311, promedio de la liga 0.2355, modelo 0.2197; el modelo fue mejor en los 15 mercados. Con historial de 80% o más pasó el 78% (dijo 85%), y en más de 2.5 goles solo el 54% (48 casos).
