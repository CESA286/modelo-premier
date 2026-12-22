# Modelo Premier League 2026-27

App web del modelo de probabilidades de la Premier League (Dixon-Coles + mercado), con cuotas, props y gráficas por jugador.

- `index.html`: la app. Se regenera en cada actualización (martes y viernes) a partir del modelo.
- `tools/hacer_sitio.py`: convierte el HTML del modelo en la página del sitio.
- `escudos.json`: URL de los escudos que da ESPN (se muestran enlazados desde ESPN; botón «Escudos» para apagarlos).
- `diseno/`: diseño «La franja» (estilo, cabecera y vistas). `hacer_sitio.py` lo aplica en cada actualización; si algo falla, deja el diseño anterior.
- `fuentes/`: Sofia Sans (licencia SIL OFL 1.1).
- `tools/equipos.py` y `diseno/equipos.js`: sección Equipos (calendario de todas las competiciones, estadísticas y jugadores; ESPN, Fantasy y football-data, sin gastar créditos).
