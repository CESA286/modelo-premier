"""Lo que cambia de una liga a otra. El diseño y las herramientas son los mismos para todas; aquí van equipos, fuentes y textos.
Uso: from ligas import cfg; L = cfg('laliga')"""
import copy

COPAS_UEFA = {'UEFA Champions League': 'Champions', 'UEFA Europa League': 'Europa League', 'UEFA Conference League': 'Conference',
              'UEFA Europa Conference League': 'Conference', 'UEFA Super Cup': 'Supercopa de Europa', 'UEFA Champions League Qualifying': 'Champions',
              'UEFA Europa League Qualifying': 'Europa League', 'UEFA Conference League Qualifying': 'Conference', 'FIFA Intercontinental Cup': 'Intercontinental'}
SIG_UEFA = {'Champions': 'CH', 'Europa League': 'EL', 'Conference': 'CO', 'Supercopa de Europa': 'SC', 'Intercontinental': 'IC'}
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
    'seriea': dict(
        n='Serie A', nl='Serie A', espn='ita.1', csv='I1_2627.csv', fantasy=False, sub='seriea', app='Serie A', logo_color=True, icono_txt='Modelo Serie A',
        e2c={'COMO': 'COM', 'ROMA': 'ROM'},
        fd={'Atalanta': 'ATA', 'Bologna': 'BOL', 'Cagliari': 'CAG', 'Como': 'COM', 'Cremonese': 'CRE', 'Empoli': 'EMP', 'Fiorentina': 'FIO', 'Frosinone': 'FRO', 'Genoa': 'GEN', 'Inter': 'INT',
            'Juventus': 'JUV', 'Lazio': 'LAZ', 'Lecce': 'LEC', 'Milan': 'MIL', 'Monza': 'MON', 'Napoli': 'NAP', 'Parma': 'PAR', 'Pisa': 'PIS', 'Roma': 'ROM', 'Salernitana': 'SAL',
            'Sampdoria': 'SAM', 'Sassuolo': 'SAS', 'Spezia': 'SPE', 'Torino': 'TOR', 'Udinese': 'UDI', 'Venezia': 'VEN', 'Verona': 'VER'},
        comp={'Italian Serie A': 'Serie A', 'Serie A': 'Serie A', 'Coppa Italia': 'Copa Italia', 'Italian Coppa Italia': 'Copa Italia', 'Italian Supercoppa': 'Supercopa de Italia', **COPAS_UEFA},
        sig={'Copa Italia': 'CI', 'Supercopa de Italia': 'SI', **SIG_UEFA}, cl={'Serie A': 12, 'Copa Italia': 2192, **CL_UEFA},
        pm=('sea', 'sea'), asc25=['SAS', 'PIS', 'CRE'],
        # sin veredicto: de 2023 a 2026, con 60% o más prometía 63% y acertó 56% en goles (300 casos) y 51% en ambos anotan (72)
        ver={'o': 2, 'b': 2},
        nom=[('atalanta', 'ATA'), ('bologna', 'BOL'), ('cagliari', 'CAG'), ('como', 'COM'), ('fiorentina', 'FIO'), ('frosinone', 'FRO'), ('genoa', 'GEN'), ('internazionale', 'INT'), ('juventus', 'JUV'),
             ('lazio', 'LAZ'), ('lecce', 'LEC'), ('ac milan', 'MIL'), ('monza', 'MON'), ('napoli', 'NAP'), ('parma', 'PAR'), ('roma', 'ROM'), ('sassuolo', 'SAS'), ('torino', 'TOR'), ('udinese', 'UDI'),
             ('venezia', 'VEN'), ('inter ', 'INT'), ('milan', 'MIL')],
        nb=dict(ATA='Atalanta', BOL='Bolonia', CAG='Cagliari', COM='Como', FIO='Fiorentina', FRO='Frosinone', GEN='Génova', INT='Inter', JUV='Juventus', LAZ='Lazio', LEC='Lecce', MIL='Milan', MON='Monza',
                NAP='Nápoles', PAR='Parma', ROM='Roma', SAS='Sassuolo', TOR='Torino', UDI='Udinese', VEN='Venecia'),
        corto=dict(MIL='Milan', VER='Verona'),
        kit=dict(ATA=['#1E71B8', '#111111'], BOL=['#A21C26', '#1A2F48'], CAG=['#B0142B', '#0B2A5B'], COM=['#2B5FD9', '#FFFFFF'], FIO=['#5B35A8', '#FFFFFF'], FRO=['#FFD200', '#0047AB'], GEN=['#B01030', '#1B2A4A'],
                 INT=['#0B62B5', '#111111'], JUV=['#17181a', '#FFFFFF'], LAZ=['#87D0F2', '#0B2A5B'], LEC=['#FFE100', '#D71920'], MIL=['#D8121A', '#17181a'], MON=['#E2001A', '#FFFFFF'], NAP=['#1A9BD7', '#FFFFFF'],
                 PAR=['#F7C600', '#1B3F94'], ROM=['#8E1F2F', '#F0BC42'], SAS=['#00A752', '#17181a'], TOR=['#8A1E03', '#F2E6DC'], UDI=['#17181a', '#FFFFFF'], VEN=['#0B6B3A', '#F28C28']),
        # 510 partidos de Serie A desde 2025-26
        jr=[[1,0,0.45,0.12,0,0.12,-0.11,0.11,0,0.12],[0,1,0,0.53,0.08,0.18,0,0,0,0],[0.45,0,1,0,0.58,0,0.24,0,0,0.08],[0.12,0.53,0,1,0,0.63,-0.15,0.29,0,0],[0,0.08,0.58,0,1,0,0.47,0,0,0],[0.12,0.18,0,0.63,0,1,-0.12,0.49,0,-0.1],[-0.11,0,0.24,-0.15,0.47,-0.12,1,0,0,0],[0.11,0,0,0.29,0,0.49,0,1,0,0],[0,0,0,0,0,0,0,0,1,0.11],[0.12,0,0.08,0,0,-0.1,0,0,0.11,1]]),
    'bundesliga': dict(
        n='Bundesliga', nl='Bundesliga', espn='ger.1', csv='D1_2627.csv', fantasy=False, sub='bundesliga', app='Bundesliga', logo_color=True, icono_txt='Modelo Bundesliga',
        e2c={'DOR': 'BVB', 'FCA': 'AUG', 'HDH': 'FCH', 'MUN': 'FCB'},
        fd={'Augsburg': 'AUG', 'Bayern Munich': 'FCB', 'Bochum': 'BOC', 'Darmstadt': 'D98', 'Dortmund': 'BVB', 'Ein Frankfurt': 'SGE', 'Elversberg': 'ELV', 'FC Koln': 'KOE', 'Freiburg': 'SCF',
            'Hamburg': 'HSV', 'Heidenheim': 'FCH', 'Hertha': 'BSC', 'Hoffenheim': 'TSG', 'Holstein Kiel': 'KSV', 'Leverkusen': 'B04', "M'gladbach": 'BMG', 'Mainz': 'M05', 'Paderborn': 'SCP',
            'RB Leipzig': 'RBL', 'Schalke 04': 'S04', 'St Pauli': 'STP', 'Stuttgart': 'VFB', 'Union Berlin': 'FCU', 'Werder Bremen': 'SVW', 'Wolfsburg': 'WOB'},
        comp={'German Bundesliga': 'Bundesliga', 'Bundesliga': 'Bundesliga', 'German Cup': 'Copa de Alemania', 'German DFB Pokal': 'Copa de Alemania', 'German Supercup': 'Supercopa de Alemania', **COPAS_UEFA},
        sig={'Copa de Alemania': 'CA', 'Supercopa de Alemania': 'SA', **SIG_UEFA}, cl={'Bundesliga': 10, 'Copa de Alemania': 2061, **CL_UEFA},
        pm=('bundesliga', 'bun'), asc25=['HSV', 'KOE'],
        nom=[('augsburg', 'AUG'), ('leverkusen', 'B04'), ('gladbach', 'BMG'), ('dortmund', 'BVB'), ('elversberg', 'ELV'), ('bayern', 'FCB'), ('union berlin', 'FCU'), ('hamburg', 'HSV'), ('köln', 'KOE'),
             ('koln', 'KOE'), ('cologne', 'KOE'), ('mainz', 'M05'), ('leipzig', 'RBL'), ('schalke', 'S04'), ('freiburg', 'SCF'), ('paderborn', 'SCP'), ('frankfurt', 'SGE'), ('bremen', 'SVW'),
             ('hoffenheim', 'TSG'), ('stuttgart', 'VFB')],
        nb=dict(AUG='Augsburg', B04='Leverkusen', BMG='Gladbach', BVB='Dortmund', ELV='Elversberg', FCB='Bayern', FCU='Union Berlín', HSV='Hamburgo', KOE='Colonia', M05='Mainz', RBL='Leipzig',
                S04='Schalke', SCF='Friburgo', SCP='Paderborn', SGE='Fráncfort', SVW='Bremen', TSG='Hoffenheim', VFB='Stuttgart'),
        corto=dict(AUG='Augsburg', B04='Leverkusen', BMG='Gladbach', BVB='Dortmund', ELV='Elversberg', FCB='Bayern', M05='Mainz', RBL='Leipzig', S04='Schalke', SGE='Fráncfort', SVW='Bremen'),
        kit=dict(AUG=['#BA3733', '#46714D'], B04=['#E32221', '#17181a'], BMG=['#0B8F4D', '#FFFFFF'], BVB=['#FDE100', '#17181a'], ELV=['#17181a', '#FFFFFF'], FCB=['#DC052D', '#FFFFFF'], FCU=['#D4011D', '#F2C500'],
                 HSV=['#0A3F86', '#FFFFFF'], KOE=['#ED1C24', '#FFFFFF'], M05=['#C3141E', '#FFFFFF'], RBL=['#DD0741', '#0C2043'], S04=['#0B57B0', '#FFFFFF'], SCF=['#C8102E', '#17181a'], SCP=['#0B5CB0', '#17181a'],
                 SGE=['#17181a', '#E1000F'], SVW=['#1D9053', '#FFFFFF'], TSG=['#1C63B7', '#FFFFFF'], VFB=['#FFFFFF', '#E32219']),
        # 405 partidos de Bundesliga desde 2025-26
        jr=[[1,0,0.53,0,0.18,0,-0.1,0,0,0.1],[0,1,0,0.63,0,0.27,0,0,0,0],[0.53,0,1,0,0.62,0,0.14,-0.1,0,0],[0,0.63,0,1,0,0.61,0,0.2,0.07,-0.1],[0.18,0,0.62,0,1,0,0.41,-0.1,0,0],[0,0.27,0,0.61,0,1,-0.09,0.45,0.08,-0.11],[-0.1,0,0.14,0,0.41,-0.09,1,0.09,0,-0.07],[0,0,-0.1,0.2,-0.1,0.45,0.09,1,0.1,0],[0,0,0,0.07,0,0.08,0,0.1,1,0.14],[0.1,0,0,-0.1,0,-0.11,-0.07,0,0.14,1]]),
    'ligue1': dict(
        n='Ligue 1', nl='Ligue 1', espn='fra.1', csv='F1_2627.csv', fantasy=False, sub='ligue1', app='Ligue 1', icono_txt='Modelo Ligue 1',
        e2c={'MNS': 'LMS', 'RCL': 'LEN', 'LILL': 'LIL', 'LYON': 'LYO', 'OLM': 'MAR', 'NICE': 'NIC', 'PAR': 'PFC', 'TRY': 'TRO'},
        fd={'Ajaccio': 'AJA', 'Angers': 'ANG', 'Auxerre': 'AUX', 'Brest': 'BRE', 'Clermont': 'CLE', 'Le Havre': 'HAC', 'Le Mans': 'LMS', 'Lens': 'LEN', 'Lille': 'LIL', 'Lorient': 'LOR', 'Lyon': 'LYO',
            'Marseille': 'MAR', 'Metz': 'MET', 'Monaco': 'MON', 'Montpellier': 'MPL', 'Nantes': 'NAN', 'Nice': 'NIC', 'Paris FC': 'PFC', 'Paris SG': 'PSG', 'Reims': 'REI', 'Rennes': 'REN',
            'St Etienne': 'STE', 'Strasbourg': 'STR', 'Toulouse': 'TOU', 'Troyes': 'TRO'},
        comp={'French Ligue 1': 'Ligue 1', 'Ligue 1': 'Ligue 1', 'Coupe de France': 'Copa de Francia', 'French Coupe de France': 'Copa de Francia', 'French Trophee des Champions': 'Supercopa de Francia', **COPAS_UEFA},
        sig={'Copa de Francia': 'CF', 'Supercopa de Francia': 'SF', **SIG_UEFA}, cl={'Ligue 1': 9, 'Copa de Francia': 182, **CL_UEFA},
        pm=('ligue-1', 'fl1'), asc25=['LOR', 'PFC', 'MET'],
        nom=[('angers', 'ANG'), ('auxerre', 'AUX'), ('brest', 'BRE'), ('havre', 'HAC'), ('le mans', 'LMS'), ('lens', 'LEN'), ('lille', 'LIL'), ('lorient', 'LOR'), ('lyon', 'LYO'), ('marseille', 'MAR'),
             ('monaco', 'MON'), ('nice', 'NIC'), ('paris fc', 'PFC'), ('saint-germain', 'PSG'), ('saint germain', 'PSG'), ('rennais', 'REN'), ('rennes', 'REN'), ('strasbourg', 'STR'), ('toulouse', 'TOU'), ('troyes', 'TRO')],
        nb=dict(ANG='Angers', AUX='Auxerre', BRE='Brest', HAC='Le Havre', LEN='Lens', LIL='Lille', LMS='Le Mans', LOR='Lorient', LYO='Lyon', MAR='Marsella', MON='Mónaco', NIC='Niza', PFC='Paris FC', PSG='PSG',
                REN='Rennes', STR='Estrasburgo', TOU='Toulouse', TRO='Troyes'),
        corto=dict(PSG='PSG'),
        kit=dict(ANG=['#17181a', '#FFFFFF'], AUX=['#1B5FB5', '#FFFFFF'], BRE=['#E30613', '#FFFFFF'], HAC=['#6FB1E4', '#0B2F5B'], LMS=['#C8102E', '#FFD200'], LEN=['#FFD200', '#C8102E'], LIL=['#D4101E', '#22335A'],
                 LOR=['#F58220', '#17181a'], LYO=['#1A4AA0', '#DA291C'], MAR=['#2FAEE0', '#FFFFFF'], MON=['#E4002B', '#FFFFFF'], NIC=['#C8102E', '#17181a'], PFC=['#21409A', '#FFFFFF'], PSG=['#0C4A86', '#DA291C'],
                 REN=['#D50F1F', '#17181a'], STR=['#0072CE', '#FFFFFF'], TOU=['#6E2C8B', '#FFFFFF'], TRO=['#0B5CB8', '#FFFFFF']),
        # 405 partidos de Ligue 1 desde 2025-26
        jr=[[1,0.11,0.5,0.08,0.13,0.15,-0.19,0.1,0,0.12],[0.11,1,0.1,0.57,0.17,0.28,0.15,0,0,0],[0.5,0.1,1,0,0.61,0,0.14,0,0,0],[0.08,0.57,0,1,0,0.64,0,0.23,0,0],[0.13,0.17,0.61,0,1,0,0.46,0,0,0],[0.15,0.28,0,0.64,0,1,-0.12,0.45,0,-0.1],[-0.19,0.15,0.14,0,0.46,-0.12,1,0.11,0,-0.09],[0.1,0,0,0.23,0,0.45,0.11,1,0,0],[0,0,0,0,0,0,0,0,1,0.13],[0.12,0,0,0,0,-0.1,-0.09,0,0.13,1]]),
}


def cfg(k):
    c = copy.deepcopy(LIGAS[k]); c['k'] = k
    # mínimo para dar veredicto en más/menos de 2.5 (o) y ambos anotan (b); 2 = nunca
    c['ver'] = c.get('ver') or {'o': .595, 'b': .595}
    c['pri25'] = {t: {'a': -.28, 'd': .27} for t in c['asc25']}
    return c


def js(c):
    """Lo que necesita el código de la página (var LIGA)."""
    d = {k: c[k] for k in ('k', 'n', 'nl', 'corto', 'kit', 'sig', 'cl', 'jr', 'fantasy', 'pri25', 'ver')}
    d['ligas'] = [[o['app'], ('' if not c['sub'] else '../') + (o['sub'] + '/' if o['sub'] else ('' if c['sub'] else './')), k == c['k']] for k, o in LIGAS.items()]
    return d
