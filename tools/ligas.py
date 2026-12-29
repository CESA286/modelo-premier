"""Lo que cambia de una liga a otra. El diseño y las herramientas son los mismos para todas; aquí van equipos, fuentes y textos.
Uso: from ligas import cfg; L = cfg('laliga')"""
import copy

COPAS_UEFA = {'UEFA Champions League': 'Champions', 'UEFA Europa League': 'Europa League', 'UEFA Conference League': 'Conference',
              'UEFA Europa Conference League': 'Conference', 'UEFA Super Cup': 'Supercopa de Europa'}
SIG_UEFA = {'Champions': 'CH', 'Europa League': 'EL', 'Conference': 'CO', 'Supercopa de Europa': 'SC'}
CL_UEFA = {'Champions': 2, 'Europa League': 2310, 'Conference': 20296}

LIGAS = {
    'premier': dict(
        n='Premier', nl='Premier League', espn='eng.1', csv='E0_2627.csv', fantasy=True, sub='', app='Premier', icono_txt='Modelo Premier League',
        e2c={'MAN': 'MUN', 'MNC': 'MCI'},
        fd={'Arsenal': 'ARS', 'Aston Villa': 'AVL', 'Bournemouth': 'BOU', 'Brentford': 'BRE', 'Brighton': 'BHA', 'Burnley': 'BUR', 'Chelsea': 'CHE', 'Coventry': 'COV',
            'Crystal Palace': 'CRY', 'Everton': 'EVE', 'Fulham': 'FUL', 'Hull': 'HUL', 'Ipswich': 'IPS', 'Leeds': 'LEE', 'Leicester': 'LEI', 'Liverpool': 'LIV', 'Man City': 'MCI',
            'Man United': 'MUN', 'Newcastle': 'NEW', "Nott'm Forest": 'NFO', 'Southampton': 'SOU', 'Sunderland': 'SUN', 'Tottenham': 'TOT', 'West Ham': 'WHU', 'Wolves': 'WOL'},
        comp={'Premier League': 'Premier', 'English Premier League': 'Premier', 'Carabao Cup': 'Carabao Cup', 'English Carabao Cup': 'Carabao Cup',
              'English FA Cup': 'FA Cup', 'FA Cup': 'FA Cup', 'English FA Community Shield': 'Community Shield', 'FA Community Shield': 'Community Shield', **COPAS_UEFA},
        sig={'FA Cup': 'FA', 'Carabao Cup': 'CC', 'Community Shield': 'CS', **SIG_UEFA}, cl={'Premier': 23, 'FA Cup': 40, 'Carabao Cup': 41, **CL_UEFA},
        pm=('epl', 'epl'), asc25=['LEE', 'BUR', 'SUN'],
        nom=[('arsenal', 'ARS'), ('aston villa', 'AVL'), ('bournemouth', 'BOU'), ('brentford', 'BRE'), ('brighton', 'BHA'), ('chelsea', 'CHE'), ('coventry', 'COV'),
             ('crystal palace', 'CRY'), ('everton', 'EVE'), ('fulham', 'FUL'), ('hull', 'HUL'), ('ipswich', 'IPS'), ('leeds', 'LEE'), ('liverpool', 'LIV'),
             ('manchester city', 'MCI'), ('manchester united', 'MUN'), ('newcastle', 'NEW'), ('nottingham', 'NFO'), ('sunderland', 'SUN'), ('tottenham', 'TOT')],
        nb=dict(ARS='Arsenal', AVL='Aston Villa', BOU='Bournemouth', BRE='Brentford', BHA='Brighton', CHE='Chelsea', COV='Coventry', CRY='Crystal Palace', EVE='Everton', FUL='Fulham',
                HUL='Hull City', IPS='Ipswich', LEE='Leeds', LIV='Liverpool', MCI='Man City', MUN='Man United', NEW='Newcastle', NFO='Nottm Forest', SUN='Sunderland', TOT='Tottenham'),
        corto=dict(MCI='Man City', MUN='Man United', NFO='Nottm Forest', TOT='Tottenham', NEW='Newcastle', COV='Coventry', IPS='Ipswich', LEE='Leeds', HUL='Hull City'),
        # camisetas: principal y alterna, ajustadas para que se distingan sobre fondo claro y oscuro
        kit=dict(LEE=['#FFCD00', '#1D428A'], TOT=['#132257', '#FFFFFF'], FUL=['#FFFFFF', '#C8102E'], NEW=['#241F20', '#FFFFFF'], BOU=['#DA291C', '#8c1a12'], AVL=['#7a1a45', '#95BFE5'],
                 CRY=['#1B458F', '#C4122E'], BRE=['#D3101B', '#F6C945'], LIV=['#C8102E', '#00A398'], NFO=['#DD0000', '#FFFFFF'], SUN=['#EB172B', '#FFFFFF'], MUN=['#DA291C', '#FBE122'],
                 ARS=['#D9030A', '#F2D24B'], EVE=['#1f47b5', '#FFFFFF'], CHE=['#1450a8', '#FFFFFF'], IPS=['#1b52b8', '#FFFFFF']),
        jr=None),
    'laliga': dict(
        n='LaLiga', nl='LaLiga', espn='esp.1', csv='SP1_2627.csv', fantasy=False, sub='laliga', app='LaLiga', icono_txt='Modelo LaLiga',
        e2c={'MCF': 'MAL'},
        fd={'Alaves': 'ALA', 'Almeria': 'ALM', 'Ath Bilbao': 'ATH', 'Ath Madrid': 'ATM', 'Barcelona': 'BAR', 'Betis': 'BET', 'Cadiz': 'CAD', 'Celta': 'CEL', 'Elche': 'ELC', 'Espanol': 'ESP',
            'Getafe': 'GET', 'Girona': 'GIR', 'Granada': 'GRA', 'La Coruna': 'DEP', 'Las Palmas': 'LPA', 'Leganes': 'LEG', 'Levante': 'LEV', 'Malaga': 'MAL', 'Mallorca': 'MLL', 'Osasuna': 'OSA',
            'Oviedo': 'OVI', 'Real Madrid': 'RMA', 'Santander': 'RAC', 'Sevilla': 'SEV', 'Sociedad': 'RSO', 'Valencia': 'VAL', 'Valladolid': 'VLD', 'Vallecano': 'RAY', 'Villarreal': 'VIL'},
        comp={'Spanish LALIGA': 'LaLiga', 'LALIGA': 'LaLiga', 'Spanish Copa del Rey': 'Copa del Rey', 'Copa del Rey': 'Copa del Rey', 'Spanish Supercopa': 'Supercopa de España',
              'Spanish Super Cup': 'Supercopa de España', 'Spanish Supercopa de España': 'Supercopa de España', 'Supercopa de España': 'Supercopa de España', **COPAS_UEFA},
        sig={'Copa del Rey': 'CR', 'Supercopa de España': 'SE', **SIG_UEFA}, cl={'LaLiga': 15, 'Copa del Rey': 80, 'Supercopa de España': 431, **CL_UEFA},
        pm=('la-liga', 'lal'), asc25=['LEV', 'ELC', 'OVI'],
        nom=[('alav', 'ALA'), ('athletic', 'ATH'), ('tico de madrid', 'ATM'), ('atletico madrid', 'ATM'), ('atlético madrid', 'ATM'), ('barcelona', 'BAR'), ('betis', 'BET'), ('celta', 'CEL'),
             ('coru', 'DEP'), ('elche', 'ELC'), ('espanyol', 'ESP'), ('getafe', 'GET'), ('levante', 'LEV'), ('málaga', 'MAL'), ('malaga', 'MAL'), ('osasuna', 'OSA'), ('racing', 'RAC'),
             ('rayo', 'RAY'), ('real madrid', 'RMA'), ('real sociedad', 'RSO'), ('sevilla', 'SEV'), ('valencia', 'VAL'), ('villarreal', 'VIL')],
        nb=dict(ALA='Alavés', ATH='Athletic Club', ATM='Atlético', BAR='Barcelona', BET='Betis', CEL='Celta', DEP='Deportivo', ELC='Elche', ESP='Espanyol', GET='Getafe', LEV='Levante', MAL='Málaga',
                OSA='Osasuna', RAC='Racing', RAY='Rayo', RMA='Real Madrid', RSO='Real Sociedad', SEV='Sevilla', VAL='Valencia', VIL='Villarreal'),
        corto=dict(ATH='Athletic', ATM='Atlético', BAR='Barcelona', BET='Betis', CEL='Celta', DEP='Deportivo', RAC='Racing', RAY='Rayo', RSO='Real Sociedad', OVI='Oviedo', VLD='Valladolid'),
        kit=dict(ALA=['#1257A8', '#FFFFFF'], ATH=['#D8202A', '#FFFFFF'], ATM=['#CB3524', '#272E61'], BAR=['#A50044', '#EDBB00'], BET=['#0B9A54', '#FFFFFF'], CEL=['#8AC3EE', '#C8102E'],
                 DEP=['#1F5FBF', '#FFFFFF'], ELC=['#0B7A3B', '#FFFFFF'], ESP=['#1687D0', '#FFFFFF'], GET=['#1450a8', '#7F1734'], LEV=['#B4053F', '#0E4C92'], MAL=['#3AA0DC', '#FFFFFF'],
                 OSA=['#C8161D', '#0A346F'], RAC=['#00A651', '#FFFFFF'], RAY=['#FFFFFF', '#E2001A'], RMA=['#FFFFFF', '#6B4FA0'], RSO=['#1a5fb4', '#FFFFFF'], SEV=['#FFFFFF', '#D4021D'],
                 VAL=['#FFFFFF', '#F18E00'], VIL=['#FFE667', '#005187']),
        # relación entre goles, tiros a puerta, tiros, córners y tarjetas en un mismo partido (tools/correlaciones.py, 525 partidos de LaLiga 2025-26)
        jr=[[1,0.07,0.42,0.11,0.07,0.17,-0.1,0.08,-0.12,0],[0.07,1,0,0.51,0,0.13,0,-0.12,0.09,0],[0.42,0,1,0,0.58,0,0.26,0,-0.07,0],[0.11,0.51,0,1,0,0.62,0,0.26,0,0],[0.07,0,0.58,0,1,0,0.49,-0.12,0,0.13],[0.17,0.13,0,0.62,0,1,-0.12,0.41,0,-0.1],[-0.1,0,0.26,0,0.49,-0.12,1,0.11,0,0.1],[0.08,-0.12,0,0.26,-0.12,0.41,0.11,1,0,0],[-0.12,0.09,-0.07,0,0,0,0,0,1,0.19],[0,0,0,0,0.13,-0.1,0.1,0,0.19,1]]),
}


def cfg(k):
    c = copy.deepcopy(LIGAS[k]); c['k'] = k
    c['pri25'] = {t: {'a': -.28, 'd': .27} for t in c['asc25']}
    return c


def js(c):
    """Lo que necesita el código de la página (var LIGA)."""
    d = {k: c[k] for k in ('k', 'n', 'nl', 'corto', 'kit', 'sig', 'cl', 'jr', 'fantasy', 'pri25')}
    d['ligas'] = [[o['app'], ('' if not c['sub'] else '../') + (o['sub'] + '/' if o['sub'] else ('' if c['sub'] else './')), k == c['k']] for k, o in LIGAS.items()]
    return d
