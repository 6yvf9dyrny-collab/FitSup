#!/usr/bin/env python3
"""Genera tools/tassonomia-muscoli.json: proposta di tassonomia muscolare granulare
e mappatura esercizio -> gruppo / sotto-muscolo / secondari per i 250 esercizi di
public/esercizi.json. NON modifica public/esercizi.json né public/index.html.

Evidenze: research/notes/final_report_muscle-taxonomy-exercise-emg-c4d762.md

Uso: python3 tools/tassonomia_build.py
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ---------------------------------------------------------------- tassonomia
# gruppo: (etichetta per l'utente, [(id, etichetta, nome anatomico)])
GRUPPI = [
    ("petto", "Petto", [
        ("petto_alto", "Petto alto", "Gran pettorale, fascio clavicolare"),
        ("petto_medio", "Petto centrale", "Gran pettorale, fascio sternocostale"),
        ("petto_basso", "Petto basso", "Gran pettorale, fascio addominale (costale inferiore)"),
    ]),
    ("spalle", "Spalle", [
        ("delt_ant", "Deltoide anteriore", "Deltoide, parte clavicolare"),
        ("delt_lat", "Deltoide laterale", "Deltoide, parte acromiale"),
        ("delt_post", "Deltoide posteriore", "Deltoide, parte spinale"),
        ("cuffia", "Cuffia dei rotatori", "Sovraspinato, infraspinato, piccolo rotondo, sottoscapolare"),
    ]),
    ("dorsali", "Dorsali", [
        ("gran_dorsale", "Gran dorsale", "Muscolo gran dorsale"),
        ("grande_rotondo", "Grande rotondo", "Muscolo grande rotondo"),
    ]),
    ("trapezio", "Trapezio e romboidi", [
        ("trap_sup", "Trapezio alto", "Trapezio, parte discendente"),
        ("trap_medio", "Trapezio medio", "Trapezio, parte trasversa"),
        ("trap_inf", "Trapezio basso", "Trapezio, parte ascendente"),
        ("romboidi", "Romboidi", "Romboide maggiore e minore"),
    ]),
    ("dentato", "Dentato", [
        ("dentato_ant", "Dentato anteriore", "Muscolo dentato anteriore"),
    ]),
    ("bicipiti", "Bicipiti", [
        ("bic_lungo", "Bicipite capo lungo", "Bicipite brachiale, capo lungo"),
        ("bic_breve", "Bicipite capo breve", "Bicipite brachiale, capo breve"),
        ("brachiale", "Brachiale", "Muscolo brachiale"),
    ]),
    ("tricipiti", "Tricipiti", [
        ("tri_lungo", "Tricipite capo lungo", "Tricipite brachiale, capo lungo"),
        ("tri_laterale", "Tricipite capo laterale", "Tricipite brachiale, capo laterale"),
        ("tri_mediale", "Tricipite capo mediale", "Tricipite brachiale, capo mediale"),
    ]),
    ("avambracci", "Avambracci", [
        ("brachioradiale", "Brachioradiale", "Muscolo brachioradiale"),
        ("flessori_polso", "Flessori di polso e dita", "Flessori radiale e ulnare del carpo, palmare lungo, flessori delle dita"),
        ("estensori_polso", "Estensori di polso e dita", "Estensori radiali e ulnare del carpo, estensore delle dita"),
    ]),
    ("addome", "Addome", [
        ("retto_addome", "Retto dell'addome", "Muscolo retto dell'addome"),
        ("obliqui", "Obliqui", "Obliquo esterno e interno dell'addome"),
        ("trasverso", "Trasverso dell'addome", "Muscolo trasverso dell'addome"),
    ]),
    ("lombari", "Lombari", [
        ("erettori", "Erettori spinali", "Ileocostale, lunghissimo, spinale; multifido"),
        ("quadrato_lombi", "Quadrato dei lombi", "Muscolo quadrato dei lombi"),
    ]),
    ("glutei", "Glutei", [
        ("gluteo_grande", "Grande gluteo", "Muscolo grande gluteo"),
        ("gluteo_medio", "Medio gluteo", "Muscolo medio gluteo"),
        ("gluteo_piccolo", "Piccolo gluteo", "Muscolo piccolo gluteo"),
    ]),
    ("quadricipiti", "Quadricipiti", [
        ("retto_femorale", "Retto femorale", "Quadricipite, retto femorale (biarticolare)"),
        ("vasti", "Vasti", "Vasto laterale, vasto mediale, vasto intermedio"),
    ]),
    ("femorali", "Femorali", [
        ("bic_femorale", "Bicipite femorale", "Bicipite femorale, capo lungo e capo breve"),
        ("semitendinoso", "Semitendinoso", "Muscolo semitendinoso"),
        ("semimembranoso", "Semimembranoso", "Muscolo semimembranoso"),
    ]),
    ("adduttori", "Adduttori", [
        ("grande_adduttore", "Grande adduttore", "Muscolo grande adduttore"),
        ("adduttore_lungo", "Adduttore lungo e breve", "Adduttore lungo, adduttore breve, pettineo, gracile"),
    ]),
    ("polpacci", "Polpacci", [
        ("gastrocnemio", "Gastrocnemio", "Gastrocnemio, capo mediale e laterale"),
        ("soleo", "Soleo", "Muscolo soleo"),
    ]),
    ("tibiali", "Tibiali", [
        ("tibiale_ant", "Tibiale anteriore", "Muscolo tibiale anteriore"),
    ]),
    ("flessori_anca", "Flessori dell'anca", [
        ("ileopsoas", "Ileopsoas", "Grande psoas e iliaco"),
        ("tfl", "Tensore della fascia lata", "Muscolo tensore della fascia lata"),
    ]),
]

SUB2GRP = {s[0]: g for g, _, subs in GRUPPI for s in subs}
GRP = {g for g, _, _ in GRUPPI}

# vecchia etichetta -> (gruppo, sotto-muscolo vincolato o None)
VECCHIO = {
    "Petto": ("petto", None), "Petto alto": ("petto", "petto_alto"), "Petto basso": ("petto", "petto_basso"),
    "Schiena": ("dorsali", None), "Trapezio": ("trapezio", None),
    "Deltoidi anteriori": ("spalle", "delt_ant"), "Deltoidi laterali": ("spalle", "delt_lat"),
    "Deltoidi posteriori": ("spalle", "delt_post"),
    "Bicipiti": ("bicipiti", None), "Bicipiti (capo lungo)": ("bicipiti", "bic_lungo"),
    "Bicipiti (capo breve)": ("bicipiti", "bic_breve"), "Brachiale": ("bicipiti", "brachiale"),
    "Tricipiti": ("tricipiti", None), "Tricipiti (capo lungo)": ("tricipiti", "tri_lungo"),
    "Avambracci": ("avambracci", None), "Dentato": ("dentato", None), "Addome": ("addome", None),
    "Lombari": ("lombari", None), "Quadricipiti": ("quadricipiti", None), "Femorali": ("femorali", None),
    "Glutei": ("glutei", None), "Adduttori": ("adduttori", None), "Polpacci": ("polpacci", None),
    "Altro": (None, None),
    # etichette aggiunte dopo il secondo studio (P1): la cuffia non è un deltoide, i tibiali non sono «Altro»
    "Cuffia dei rotatori": ("spalle", "cuffia"), "Tibiali": ("tibiali", None),
}

# ---------------------------------------------------------------- mappatura
# indice: (sotto-muscolo principale, o gruppo se nessuna porzione prevale,
#          [secondari: sotto-muscoli o gruppi], evidenza, nota)
# evidenza: forte | moderata | debole | discordante
F, M, D, X = "forte", "moderata", "debole", "discordante"
TRI = ["tricipiti"]
PRESS = ["delt_ant", "tricipiti"]
ROWS = ["trap_medio", "romboidi", "delt_post", "bicipiti"]
PULLS = ["grande_rotondo", "trap_inf", "romboidi", "bicipiti", "brachiale"]
SQ = ["gluteo_grande", "grande_adduttore", "soleo"]
HINGE = ["semimembranoso", "gluteo_grande", "grande_adduttore", "erettori"]
CURL = ["brachiale", "brachioradiale"]

N_PANCA30 = "Inclinazione ottimale per il fascio clavicolare circa 30°; oltre 45° cresce soprattutto il deltoide anteriore."
N_CROCI_DIR = "Attribuzione basata sull'orientamento delle fibre; pochi dati EMG sui cavi, nessun dato di ipertrofia."
N_ROW = "Gomiti vicini al busto: più gran dorsale; gomiti larghi (60-90°): più trapezio medio, romboidi e deltoide posteriore. L'EMG distingue poco tra varianti."
N_PULL = "La larghezza o il tipo di presa cambia poco l'attivazione del gran dorsale; la presa supina aumenta il bicipite."
N_CURL = "Con il braccio lungo il busto i due capi lavorano in modo simile; nessuna porzione prevale in modo dimostrato."
N_CURL_FLEX = "Spalla flessa (braccio davanti): capo lungo accorciato, quindi si presume più capo breve. Ma uno studio con ecografia (2025) trova crescita simile tra curl alla Scott e Bayesian curl: la distinzione tra capi è poco dimostrata."
N_CURL_EXT = "Spalla estesa (braccio dietro): capo lungo allungato. In uno studio con ecografia (Zabaleta-Korta 2023) solo la Scott ha fatto crescere la parte distale del braccio, ma senza differenze significative tra i due esercizi; un altro studio (2025) non trova differenze tra Bayesian e Scott."
N_TRI_OH = "Braccia sopra la testa: capo lungo allungato. Maeo 2022 (risonanza): crescita del capo lungo circa 1,5 volte maggiore rispetto al pushdown."
N_TRI_EXT = "Spalla estesa o neutra: il capo lungo è accorciato, lavorano soprattutto capo laterale e mediale. Inferenza anatomica, non misurata direttamente."
N_HAMCURL = "I leg curl colpiscono soprattutto semitendinoso e capo breve del bicipite femorale (EMG ad alta densità); da seduti crescono di più i biarticolari (risonanza)."
N_HINGE = "Negli esercizi a cerniera dell'anca l'attivazione dei femorali è più uniforme che nel leg curl; gli esercizi di estensione d'anca fanno crescere di più il capo lungo del bicipite femorale (Bourne 2017, risonanza). Anche glutei e grande adduttore lavorano molto."
N_SQ = "Lo squat fa crescere i vasti ma quasi non il retto femorale; in profondità crescono anche grande gluteo e adduttori (Kubo 2019, risonanza). I femorali quasi non crescono."
N_CALF = "Ginocchio teso: gastrocnemio allungato e molto più stimolato (Kinoshita 2023, risonanza)."
N_ABS_ALTO_BASSO = "La divisione addome alto/basso non è supportata: il retto si attiva in modo simile nelle due zone."
N_HIPFLEX = "Il movimento è prodotto dai flessori dell'anca; il retto dell'addome stabilizza il bacino. Classificato in Addome per uso pratico."

M_ = {
    0: ("petto_medio", PRESS, F, None),
    1: ("petto_medio", PRESS, F, None),
    2: ("petto_medio", PRESS, M, None),
    3: ("petto_alto", ["delt_ant", "tricipiti", "petto_medio"], M, N_PANCA30),
    4: ("petto_basso", ["petto_medio", "delt_ant"], D, N_CROCI_DIR),
    5: ("petto_alto", ["delt_ant", "petto_medio"], D, N_CROCI_DIR),
    6: ("petto_medio", ["delt_ant"], M, None),
    7: ("petto_basso", ["tricipiti", "delt_ant"], M, None),
    8: ("petto_medio", ["tricipiti", "delt_ant", "dentato_ant", "retto_addome"], M, None),
    9: ("gran_dorsale", PULLS + ["delt_post"], M, N_PULL),
    10: ("gran_dorsale", ["grande_rotondo", "trap_inf", "bicipiti"], D, None),
    11: ("gran_dorsale", PULLS + ["brachioradiale"], M, N_PULL),
    12: ("gran_dorsale", ROWS + ["erettori"], M, N_ROW),
    13: ("gran_dorsale", ROWS, M, N_ROW),
    14: ("gran_dorsale", ROWS, D, N_ROW),
    15: ("gran_dorsale", ROWS, M, N_ROW),
    16: ("gran_dorsale", ROWS + ["erettori"], D, N_ROW),
    17: ("gran_dorsale", ["grande_rotondo", "tri_lungo", "petto_medio"], M, None),
    18: ("trap_sup", ["flessori_polso", "trap_medio"], M, None),
    19: ("delt_ant", ["delt_lat", "tricipiti", "trap_sup", "dentato_ant"], M, None),
    20: ("delt_ant", ["delt_lat", "tricipiti", "trap_sup", "dentato_ant", "retto_addome"], M, None),
    21: ("delt_ant", ["petto_alto", "delt_lat", "trap_sup", "dentato_ant"], M, None),
    22: ("delt_lat", ["delt_ant", "trap_sup", "cuffia", "dentato_ant"], M, None),
    23: ("delt_lat", ["delt_ant", "trap_sup", "cuffia"], M, None),
    24: ("delt_lat", ["trap_sup", "cuffia"], D, None),
    25: ("delt_post", ["delt_lat", "trap_medio", "romboidi", "cuffia"], X, "Uno studio EMG (2025) trova nelle alzate posteriori più deltoide laterale che posteriore: l'esecuzione conta molto."),
    26: ("delt_post", ["trap_medio", "trap_inf", "romboidi", "cuffia"], M, None),
    27: ("delt_post", ["trap_medio", "romboidi"], M, None),
    28: ("bicipiti", CURL + ["delt_ant"], F, "La presa EZ semi-prona sposta un po' di lavoro verso il brachioradiale. " + N_CURL),
    29: ("bicipiti", CURL, M, N_CURL),
    30: ("bic_lungo", ["bic_breve", "brachiale"], X, N_CURL_EXT),
    31: ("bic_lungo", ["bic_breve", "brachiale"], D, N_CURL_EXT),
    32: ("bic_breve", ["bic_lungo", "brachiale"], D, N_CURL_FLEX),
    33: ("bic_breve", ["bic_lungo", "brachiale"], X, N_CURL_FLEX),
    34: ("brachiale", ["brachioradiale", "bicipiti"], X, "Il brachiale lavora con qualsiasi presa ma non si misura con EMG di superficie. Sul brachioradiale gli studi non concordano: uno (2023) lo trova più attivo con presa supina che neutra."),
    35: ("bic_breve", ["bic_lungo", "brachiale"], D, N_CURL_FLEX),
    36: ("gran_dorsale", ["bicipiti", "brachiale", "petto_basso", "trap_inf"], M, "Lavora molto anche il bicipite (più che nelle trazioni prone), ma il gran dorsale resta il motore principale."),
    37: ("tri_lungo", ["tri_laterale", "tri_mediale"], D, "Con il bilanciere oltre la testa la spalla è più flessa e il capo lungo più allungato."),
    38: ("tri_laterale", ["tri_mediale", "tri_lungo"], M, N_TRI_EXT),
    39: ("tri_laterale", ["tri_mediale", "tri_lungo"], M, N_TRI_EXT),
    40: ("tri_lungo", ["tri_laterale", "tri_mediale"], F, N_TRI_OH),
    41: ("tri_lungo", ["tri_laterale", "tri_mediale"], M, N_TRI_OH),
    42: ("tri_laterale", ["tri_mediale", "petto_basso", "delt_ant"], D, N_TRI_EXT),
    43: ("tri_laterale", ["tri_mediale", "tri_lungo", "delt_post"], D, N_TRI_EXT),
    44: ("tricipiti", ["petto_medio", "delt_ant"], M, "Il petto resta molto attivo; restringere la presa aumenta il tricipite ma non lo rende l'unico motore."),
    45: ("flessori_polso", [], M, None),
    46: ("estensori_polso", [], M, None),
    47: ("brachioradiale", ["brachiale", "estensori_polso", "bicipiti"], X, "La presa prona riduce soprattutto il bicipite, quindi il brachioradiale pesa di più in proporzione; in valore assoluto però non risulta più attivo che nel curl supinato (EMG 2023)."),
    48: ("flessori_polso", ["trap_sup", "obliqui", "quadrato_lombi", "gluteo_medio"], D, None),
    49: ("dentato_ant", ["delt_ant", "petto_medio"], M, None),
    50: ("dentato_ant", ["petto_medio", "tricipiti", "delt_ant"], F, None),
    51: ("retto_addome", ["obliqui"], M, None),
    52: ("retto_addome", ["ileopsoas", "retto_femorale", "obliqui"], X, N_HIPFLEX + " " + N_ABS_ALTO_BASSO),
    53: ("retto_addome", ["obliqui", "trasverso", "gran_dorsale", "ileopsoas"], D, None),
    54: ("retto_addome", ["obliqui", "trasverso", "gluteo_grande", "delt_ant"], M, "Il trasverso non si misura con EMG di superficie; i dati mostrano soprattutto retto e obliquo esterno."),
    55: ("retto_addome", ["obliqui", "trasverso", "gran_dorsale", "delt_ant"], F, None),
    56: ("obliqui", ["trasverso", "retto_addome", "gluteo_medio"], D, None),
    57: ("erettori", ["gluteo_grande", "semitendinoso", "bic_femorale"], M, "Con la schiena che si arrotonda lavorano di più gli erettori; con la colonna neutra e cerniera d'anca, glutei e femorali."),
    58: ("bic_femorale", ["semimembranoso", "erettori", "gluteo_grande", "grande_adduttore"], X, "Cerniera d'anca con carico sulla schiena: femorali e glutei muovono, gli erettori tengono la colonna. " + N_HINGE),
    59: ("erettori", ["gluteo_grande", "trap_inf", "delt_post"], D, None),
    60: ("vasti", ["gluteo_grande", "grande_adduttore", "retto_femorale"], M, N_SQ),
    61: ("vasti", SQ + ["erettori"], F, N_SQ),
    62: ("vasti", SQ + ["erettori", "retto_addome"], M, N_SQ),
    63: ("vasti", ["gluteo_grande", "grande_adduttore"], M, "Piedi alti e larghi spostano un po' di lavoro su glutei e adduttori."),
    64: ("retto_femorale", ["vasti"], F, "Unico esercizio comune che fa crescere bene il retto femorale (risonanza); schienale più reclinato = retto più allungato. I vasti lavorano comunque molto."),
    65: ("vasti", ["gluteo_grande", "grande_adduttore", "gluteo_medio"], M, None),
    66: ("vasti", ["gluteo_grande", "grande_adduttore", "gluteo_medio"], M, "Busto inclinato in avanti e passo lungo spostano il lavoro verso il grande gluteo."),
    67: ("retto_femorale", ["vasti"], D, None),
    68: ("semitendinoso", ["bic_femorale", "semimembranoso", "gastrocnemio"], F, N_HAMCURL),
    69: ("semitendinoso", ["bic_femorale", "semimembranoso", "gastrocnemio"], M, N_HAMCURL),
    70: ("bic_femorale", HINGE, M, N_HINGE),
    71: ("bic_femorale", HINGE, M, N_HINGE),
    72: ("semitendinoso", ["bic_femorale", "gastrocnemio"], F, "Il Nordic colpisce soprattutto il semitendinoso (EMG e risonanza)."),
    73: ("gluteo_grande", ["femorali", "grande_adduttore", "vasti"], X, "L'EMG del grande gluteo è più alta che nello squat, ma la crescita misurata è simile (Plotkin 2023)."),
    74: ("gluteo_medio", ["gluteo_piccolo", "gluteo_grande", "tfl"], M, "Da seduti (anca flessa) lavorano anche le fibre alte del grande gluteo."),
    75: ("gluteo_grande", ["vasti", "grande_adduttore", "gluteo_medio"], X, "Negli affondi i quadricipiti restano molto coinvolti; il busto in avanti sposta il carico sui glutei."),
    76: ("gluteo_grande", ["femorali"], M, None),
    77: ("gluteo_grande", ["femorali", "gluteo_medio"], D, None),
    78: ("gluteo_grande", ["vasti", "gluteo_medio", "grande_adduttore"], M, "Quasi uguale a «Step-up frontale alto»: valutare se unirli."),
    79: ("adduttori", ["gluteo_grande"], D, "A seconda dell'angolo dell'anca cambia l'adduttore più attivo; dati scarsi."),
    80: ("adduttore_lungo", ["obliqui", "gluteo_medio"], M, None),
    81: ("vasti", ["grande_adduttore", "adduttore_lungo", "gluteo_grande"], X, "Il passo largo aumenta poco adduttori e glutei; i quadricipiti restano i principali. Gli adduttori crescono soprattutto con la profondità, non con la larghezza."),
    82: ("gastrocnemio", ["soleo"], F, N_CALF),
    83: ("soleo", ["gastrocnemio"], X, "Da seduti il gastrocnemio quasi non lavora; però il soleo non è cresciuto più che nel calf in piedi (Kinoshita 2023)."),
    84: ("gastrocnemio", ["soleo"], M, N_CALF),
    85: ("tibiale_ant", [], M, None),
    86: ("petto_alto", ["petto_medio", "delt_ant", "tricipiti"], M, N_PANCA30 + " Un RCT con ecografia (Chaves 2020) trova più crescita del petto alto con la panca inclinata."),
    87: ("petto_basso", ["petto_medio", "tricipiti"], X, "Alcuni studi EMG vedono più fascio basso, altri nessuna differenza rispetto alla panca piana; il deltoide anteriore lavora meno."),
    88: ("petto_medio", PRESS, M, None),
    89: ("petto_alto", ["petto_medio", "delt_ant", "tricipiti"], M, N_PANCA30),
    90: ("petto_alto", PRESS, D, None),
    91: ("petto_medio", PRESS + ["obliqui"], D, None),
    92: ("petto_medio", ["delt_ant", "bic_breve"], M, None),
    93: ("petto_alto", ["delt_ant", "petto_medio"], D, None),
    94: ("petto_medio", ["delt_ant"], D, None),
    95: ("petto_medio", ["delt_ant"], D, None),
    96: ("petto_medio", ["petto_alto", "delt_ant"], D, None),
    97: ("petto_alto", ["delt_ant", "tricipiti", "dentato_ant"], D, None),
    98: ("petto_basso", ["tricipiti", "delt_ant"], D, "Spinta verso il basso rispetto al busto, come la panca declinata. Inferenza biomeccanica."),
    99: ("petto_medio", PRESS, M, None),
    100: ("petto_medio", ["tricipiti", "delt_ant"], D, None),
    101: ("petto_medio", ["gran_dorsale", "tri_lungo", "grande_rotondo", "dentato_ant"], X, "Petto o dorsale? L'EMG mostra di solito più gran pettorale che gran dorsale."),
    102: ("petto_medio", PRESS + ["dentato_ant"], M, None),
    103: ("gran_dorsale", ["romboidi", "trap_medio", "bicipiti", "grande_rotondo"], M, N_PULL),
    104: ("gran_dorsale", ["bicipiti", "brachiale", "trap_inf"], M, N_PULL),
    105: ("gran_dorsale", ["grande_rotondo", "tri_lungo", "delt_post", "petto_basso"], M, None),
    106: ("gran_dorsale", PULLS + ["brachioradiale"], M, N_PULL),
    107: ("gran_dorsale", PULLS, M, None),
    108: ("gran_dorsale", PULLS, M, None),
    109: ("gran_dorsale", ROWS + ["erettori"], D, N_ROW),
    110: ("gran_dorsale", ["bicipiti", "trap_medio", "romboidi", "erettori"], D, N_ROW),
    111: ("gran_dorsale", ROWS, D, N_ROW),
    112: ("gran_dorsale", ROWS, D, N_ROW),
    113: ("gran_dorsale", ROWS, D, N_ROW),
    114: ("gran_dorsale", ROWS, D, N_ROW),
    115: ("gran_dorsale", ROWS, D, N_ROW),
    116: ("gran_dorsale", ROWS + ["retto_addome"], M, N_ROW),
    117: ("gran_dorsale", ROWS, D, N_ROW),
    118: ("gran_dorsale", ROWS, D, N_ROW),
    119: ("erettori", ["gluteo_grande", "vasti", "bic_femorale", "semimembranoso", "grande_adduttore", "trap_sup", "flessori_polso"], X,
          "Esercizio di tutta la catena posteriore. Nella revisione sistematica degli studi EMG gli erettori spinali (e i quadricipiti) risultano più attivi di grande gluteo e femorali; mancano studi di ipertrofia. Altre classificazioni (es. ExRx) lo mettono nei glutei."),
    120: ("erettori", ["gluteo_grande", "trap_sup", "femorali", "flessori_polso"], D, None),
    121: ("gran_dorsale", ["grande_rotondo", "tri_lungo", "petto_basso"], D, None),
    122: ("trap_sup", ["flessori_polso", "trap_medio"], M, None),
    123: ("trap_sup", ["trap_medio"], M, None),
    124: ("trap_medio", ["romboidi", "trap_inf", "delt_post"], D, None),
    125: ("delt_lat", ["trap_sup", "delt_ant", "bicipiti"], M, "Con presa larga il deltoide laterale lavora più del trapezio alto (EMG); con presa stretta cresce il trapezio."),
    126: ("delt_ant", ["delt_lat", "tricipiti", "trap_sup"], D, None),
    127: ("delt_ant", ["delt_lat", "tricipiti"], M, None),
    128: ("delt_ant", ["delt_lat", "tricipiti", "trap_sup"], M, None),
    129: ("delt_ant", ["petto_alto", "tricipiti", "dentato_ant"], D, None),
    130: ("delt_ant", ["tricipiti", "delt_lat", "trap_sup", "vasti", "gluteo_grande"], D, None),
    131: ("delt_ant", ["petto_alto", "delt_lat"], M, None),
    132: ("delt_ant", ["tricipiti", "petto_alto", "trap_sup", "dentato_ant"], D, None),
    133: ("delt_lat", ["delt_ant", "trap_sup", "cuffia"], M, None),
    134: ("delt_lat", ["cuffia", "trap_sup"], D, None),
    135: ("delt_lat", ["delt_ant", "trap_sup", "cuffia"], D, None),
    136: ("delt_lat", ["trap_sup", "delt_ant", "bicipiti"], M, None),
    137: ("delt_lat", ["trap_inf", "trap_sup", "dentato_ant"], D, None),
    138: ("delt_post", ["trap_medio", "romboidi", "cuffia"], M, None),
    139: ("delt_post", ["trap_medio", "romboidi", "cuffia"], M, None),
    140: ("delt_post", ["trap_medio", "trap_inf", "romboidi", "cuffia"], D, None),
    141: ("delt_post", ["trap_medio", "trap_inf", "romboidi", "cuffia"], D, None),
    142: ("cuffia", ["delt_post"], F, "Rotazione esterna a gomito al fianco: lavorano soprattutto infraspinato e piccolo rotondo (EMG riabilitativo)."),
    143: ("bicipiti", CURL, F, N_CURL),
    144: ("bicipiti", CURL, M, N_CURL),
    145: ("bicipiti", CURL, M, N_CURL),
    146: ("bicipiti", CURL, M, N_CURL),
    147: ("bic_breve", ["bic_lungo", "brachiale"], D, N_CURL_FLEX),
    148: ("bicipiti", CURL, M, N_CURL),
    149: ("bic_lungo", ["bic_breve", "brachiale"], D, N_CURL_EXT),
    150: ("bic_breve", ["bic_lungo", "brachiale"], D, N_CURL_FLEX),
    151: ("bicipiti", ["brachioradiale", "brachiale", "estensori_polso"], D, "Salita a palmi in su (bicipite), discesa a palmi in giù (brachioradiale ed estensori)."),
    152: ("brachiale", ["brachioradiale", "bicipiti"], D, None),
    153: ("brachiale", ["brachioradiale", "bicipiti"], D, None),
    154: ("tri_laterale", ["tri_mediale", "tri_lungo"], M, N_TRI_EXT),
    155: ("tri_mediale", ["tri_laterale", "tri_lungo"], D, "L'idea che la presa inversa colpisca il capo mediale ha poche prove."),
    156: ("tri_lungo", ["tri_laterale", "tri_mediale"], M, N_TRI_OH),
    157: ("tri_lungo", ["tri_laterale", "tri_mediale"], M, N_TRI_OH),
    158: ("tri_lungo", ["tri_laterale", "tri_mediale"], D, None),
    159: ("tricipiti", ["petto_medio", "delt_ant"], D, None),
    160: ("tri_laterale", ["tri_mediale", "tri_lungo", "delt_post"], D, N_TRI_EXT),
    161: ("tri_laterale", ["tri_mediale", "delt_ant"], D, N_TRI_EXT),
    162: ("tri_laterale", ["tri_mediale", "petto_basso", "delt_ant"], D, N_TRI_EXT),
    163: ("tricipiti", ["petto_medio", "delt_ant", "dentato_ant"], M, None),
    164: ("tricipiti", [], D, None),
    165: ("flessori_polso", [], D, None),
    166: ("flessori_polso", ["estensori_polso", "delt_ant"], D, None),
    167: ("flessori_polso", ["gran_dorsale", "trap_inf"], M, None),
    168: ("flessori_polso", [], D, "Lavorano soprattutto i flessori delle dita e i muscoli del pollice."),
    169: ("obliqui", ["quadrato_lombi", "flessori_polso", "trap_sup", "gluteo_medio"], M,
          "Portare il peso da un lato solo impegna soprattutto obliqui e quadrato dei lombi del lato opposto; la presa è secondaria."),
    170: ("dentato_ant", ["delt_ant", "petto_medio"], M, None),
    171: ("dentato_ant", ["trap_inf", "trap_sup"], M, None),
    172: ("retto_addome", ["obliqui"], F, None),
    173: ("retto_addome", ["obliqui", "ileopsoas"], M, N_ABS_ALTO_BASSO),
    174: ("retto_addome", ["obliqui"], M, None),
    175: ("retto_addome", ["ileopsoas", "obliqui", "retto_femorale", "flessori_polso"], M, N_HIPFLEX),
    176: ("retto_addome", ["ileopsoas", "obliqui", "gran_dorsale", "flessori_polso"], M, N_HIPFLEX),
    177: ("retto_addome", ["ileopsoas", "obliqui"], M, N_HIPFLEX),
    178: ("obliqui", ["retto_addome", "ileopsoas"], D, None),
    179: ("obliqui", ["retto_addome", "trasverso", "delt_ant"], D, None),
    180: ("obliqui", ["quadrato_lombi", "trasverso", "gluteo_medio", "retto_addome"], M, None),
    181: ("retto_addome", ["obliqui", "trasverso", "ileopsoas"], D, None),
    182: ("retto_addome", ["obliqui", "trasverso"], D, None),
    183: ("retto_addome", ["ileopsoas", "delt_ant", "obliqui"], D, None),
    184: ("retto_addome", ["obliqui", "trasverso", "gran_dorsale"], M, None),
    185: ("obliqui", ["retto_addome", "ileopsoas"], M, None),
    186: ("obliqui", ["trasverso", "retto_addome", "delt_ant", "gluteo_medio"], D, None),
    187: ("gluteo_grande", ["femorali", "erettori"], D, "Il busto è fermo e si estende l'anca: lavorano soprattutto glutei e femorali, come nel «Reverse hyper ai cavi»."),
    188: ("erettori", ["gluteo_grande", "gluteo_medio", "obliqui", "delt_post"], M, None),
    189: ("erettori", ["gluteo_grande", "femorali"], M, "Con la schiena che si arrotonda lavorano di più gli erettori; con la colonna neutra, glutei e femorali."),
    190: ("vasti", SQ, M, N_SQ),
    191: ("vasti", SQ + ["erettori"], M, N_SQ),
    192: ("vasti", SQ + ["erettori"], M, N_SQ),
    193: ("vasti", ["gluteo_grande", "grande_adduttore"], D, None),
    194: ("vasti", ["gluteo_grande", "grande_adduttore"], D, None),
    195: ("vasti", ["gluteo_grande", "gluteo_medio"], D, None),
    196: ("retto_femorale", ["vasti"], F, "Vedi «Leg extension»."),
    197: ("vasti", ["gluteo_grande", "grande_adduttore", "gluteo_medio"], M, None),
    198: ("vasti", ["gluteo_grande", "grande_adduttore", "gluteo_medio"], M, None),
    199: ("vasti", ["gluteo_grande", "grande_adduttore"], M, None),
    200: ("vasti", SQ, M, N_SQ),
    201: ("vasti", ["gluteo_grande", "gluteo_medio", "grande_adduttore"], D, None),
    202: ("vasti", ["retto_femorale"], D, None),
    203: ("vasti", ["gluteo_grande", "gluteo_medio"], D, "Quasi uguale a «Step-up» (classificato Glutei): valutare se unirli."),
    204: ("vasti", ["retto_femorale"], D, None),
    205: ("bic_femorale", HINGE, M, N_HINGE),
    206: ("bic_femorale", ["semimembranoso", "gluteo_grande", "gluteo_medio"], M, N_HINGE),
    207: ("semitendinoso", ["bic_femorale", "gastrocnemio"], D, N_HAMCURL),
    208: ("semitendinoso", ["bic_femorale", "gluteo_grande", "gastrocnemio"], M, N_HAMCURL),
    209: ("semitendinoso", ["bic_femorale", "gastrocnemio", "gluteo_grande"], M, None),
    210: ("bic_femorale", ["gluteo_grande", "semitendinoso", "erettori"], X, "Gli studi EMG vedono femorali e glutei entrambi molto attivi; prevalenza incerta."),
    211: ("vasti", ["gluteo_grande", "femorali", "erettori", "trap_sup", "flessori_polso"], X,
          "Con la trap bar lavorano più i quadricipiti e meno femorali ed erettori rispetto allo stacco classico (EMG)."),
    212: ("semitendinoso", ["bic_femorale", "gastrocnemio"], D, N_HAMCURL),
    213: ("gluteo_grande", ["femorali", "grande_adduttore", "vasti"], M, None),
    214: ("gluteo_grande", ["femorali", "grande_adduttore", "vasti"], M, None),
    215: ("gluteo_grande", ["gluteo_medio", "femorali"], M, None),
    216: ("gluteo_grande", ["femorali", "grande_adduttore"], M, None),
    217: ("gluteo_grande", ["femorali", "erettori"], D, None),
    218: ("gluteo_grande", ["femorali", "gluteo_medio"], D, None),
    219: ("gluteo_medio", ["gluteo_piccolo", "tfl"], M, None),
    220: ("gluteo_medio", ["gluteo_grande", "gluteo_piccolo"], D, "Da seduti lavorano anche le fibre alte del grande gluteo."),
    221: ("gluteo_grande", ["gluteo_medio"], D, None),
    222: ("gluteo_grande", ["vasti", "adduttori"], D, None),
    223: ("gluteo_grande", ["gluteo_medio", "vasti", "adduttori"], D, None),
    224: ("gluteo_medio", ["gluteo_piccolo", "tfl", "gluteo_grande"], M, None),
    225: ("gluteo_grande", ["femorali", "erettori"], D, None),
    226: ("adduttore_lungo", ["grande_adduttore"], D, None),
    227: ("adduttore_lungo", ["grande_adduttore"], D, None),
    228: ("grande_adduttore", ["vasti", "gluteo_grande", "adduttore_lungo"], D, None),
    229: ("adduttore_lungo", ["grande_adduttore"], D, None),
    230: ("adduttore_lungo", ["grande_adduttore"], M, None),
    231: ("gastrocnemio", ["soleo"], M, N_CALF),
    232: ("gastrocnemio", ["soleo"], M, N_CALF),
    233: ("gastrocnemio", ["soleo"], M, N_CALF),
    234: ("gastrocnemio", ["soleo"], M, N_CALF),
    235: ("soleo", ["gastrocnemio"], X, "Vedi «Sitting calf»."),
    236: ("polpacci", ["vasti", "gluteo_grande"], D, None),
    237: ("delt_ant", ["cuffia", "obliqui", "gluteo_grande", "tricipiti", "trap_sup"], D, None),
    238: ("gluteo_grande", ["femorali", "trap_sup", "erettori", "flessori_polso"], D, None),
    239: ("gluteo_grande", ["femorali", "delt_ant", "trap_sup", "erettori"], D, None),
    240: ("vasti", ["delt_ant", "tricipiti", "gluteo_grande", "trap_sup"], D, None),
    241: ("vasti", ["petto_medio", "tricipiti", "delt_ant", "gluteo_grande", "polpacci"], D, None),
    242: ("vasti", ["gluteo_grande", "gastrocnemio", "delt_ant", "tricipiti"], D, None),
    243: ("delt_ant", ["delt_lat", "bicipiti", "tricipiti", "obliqui", "avambracci"], D, None),
    244: ("vasti", ["gluteo_grande", "gastrocnemio", "soleo"], D, None),
    245: ("gluteo_grande", ["femorali", "vasti", "trap_sup", "erettori", "gastrocnemio"], D, None),
    246: ("vasti", ["gluteo_grande", "grande_adduttore", "gluteo_medio"], M, None),
    247: ("gran_dorsale", ROWS, D, N_ROW),
    248: ("delt_ant", ["delt_lat", "tricipiti", "trap_sup", "dentato_ant"], M, None),
    249: ("obliqui", ["cuffia", "gluteo_medio", "femorali", "quadrato_lombi"], D, None),
}

# ---------------------------------------------------------------- revisioni
# Revisione dopo gli approfondimenti HyperResearch (passi 5-6, vedi
# research/runs/muscle-taxonomy-exercise-emg-c4d762/comparisons.md).
# Regola: l'EMG misura il coinvolgimento, non la crescita; EMG da sola = al massimo
# «moderata»; il sotto-muscolo si indica solo se le prove distinguono le porzioni.
N_BIC_WHOLE = "Nessun capo del bicipite prevale in modo dimostrato: gli studi con ecografia non trovano differenze regionali tra gli esercizi (Zabaleta-Korta 2023, studio 2025). La differenza documentata è un'altra: con braccio davanti (Scott, spider) lavorano di più brachiale e brachioradiale (Kobayashi 2026)."
N_ENF_LUNGO = "Enfasi sul capo lungo, prove deboli. Con il braccio dietro il busto il capo lungo lavora più allungato (modello biomeccanico 2026) e il curl su panca inclinata fa crescere il bicipite più del curl alla Scott (Kobayashi 2026, risonanza). Però la risonanza non separa i due capi e gli studi con ecografia non trovano differenze tra le zone del braccio (Zabaleta-Korta 2023, studio 2025)."
N_ENF_BREVE = "Enfasi sul capo breve, prove deboli. Con il braccio davanti al busto il capo lungo è accorciato, quindi si presume più lavoro del capo breve, ma nessuno studio misura i due capi separatamente. Documentato invece: con il braccio davanti cresce di più il brachiale (Kobayashi 2026, risonanza)."
N_TRI_WHOLE = "Con spalla neutra o estesa il capo lungo è accorciato, ma nessuno studio dimostra che il capo laterale o mediale prevalga: tricipite intero."
N_HINGE_REV = "Femorali senza un capo prevalente: un'analisi indica il semitendinoso, l'EMG ad alta densità non vede differenze, e l'unico studio di crescita (Bourne 2017, risonanza) riguarda l'estensione d'anca a 45° e favorisce il capo lungo del bicipite femorale. Glutei e grande adduttore lavorano molto."
N_DEAD = "Muscolo principale = quello che produce il movimento (momento all'anca). Gli erettori spinali hanno l'EMG più alta nelle revisioni, ma lavorano in isometria per tenere la colonna: sono stabilizzatori. Mancano studi di crescita."
N_HIPFLEX_CO = "Il movimento è prodotto soprattutto dai flessori dell'anca (ileopsoas, EMG intramuscolare); il retto dell'addome è co-principale e stabilizza il bacino."
REV = {
    # petto
    1: dict(ev=M), 0: dict(ev=M),
    6: dict(p="petto", ev=D, nota="Dopo 12 settimane di pec deck il petto alto e quello centrale crescono in modo uguale (ecografia): nessuna zona prevale."),
    7: dict(ev=D),
    87: dict(p="petto_medio", sec=["petto_basso", "tricipiti"], ev=X, nota="Alcuni studi EMG vedono più fascio basso, altri nessuna differenza dalla panca piana; il deltoide anteriore lavora meno."),
    # spalle
    26: dict(ev=D),
    # bicipiti: i capi restano come «enfasi» con prove deboli o discordanti
    # (revisione dicembre 2026, vedi N_ENF_LUNGO / N_ENF_BREVE)
    30: dict(p="bic_lungo", sec=["bic_breve", "brachiale"], ev=X, nota=N_ENF_LUNGO),
    31: dict(p="bic_lungo", sec=["bic_breve", "brachiale"], ev=D, nota=N_ENF_LUNGO),
    149: dict(p="bic_lungo", sec=["bic_breve", "brachiale"], ev=D, nota=N_ENF_LUNGO),
    32: dict(p="bic_breve", sec=["bic_lungo", "brachiale", "brachioradiale"], ev=D, nota=N_ENF_BREVE),
    33: dict(p="bic_breve", sec=["bic_lungo", "brachiale", "brachioradiale"], ev=X, nota=N_ENF_BREVE),
    150: dict(p="bic_breve", sec=["bic_lungo", "brachiale", "brachioradiale"], ev=D, nota=N_ENF_BREVE),
    35: dict(p="bicipiti", sec=["brachiale", "brachioradiale"], ev=D, nota=N_BIC_WHOLE),
    147: dict(p="bicipiti", sec=["brachiale", "brachioradiale"], ev=D, nota=N_BIC_WHOLE),
    # tricipiti: laterale/mediale -> intero
    37: dict(p="tricipiti", nota="Con il bilanciere oltre la testa il capo lungo è più allungato, ma senza dati diretti."),
    158: dict(p="tricipiti"),
    38: dict(p="tricipiti", sec=[], nota=N_TRI_WHOLE), 39: dict(p="tricipiti", sec=[], nota=N_TRI_WHOLE),
    154: dict(p="tricipiti", sec=[], nota=N_TRI_WHOLE), 155: dict(p="tricipiti", sec=[], nota="L'idea che la presa inversa colpisca il capo mediale non ha prove."),
    42: dict(p="tricipiti", sec=["petto_basso", "delt_ant"], nota=N_TRI_WHOLE),
    43: dict(p="tricipiti", sec=["delt_post"], nota=N_TRI_WHOLE),
    160: dict(p="tricipiti", sec=["delt_post"], nota=N_TRI_WHOLE),
    161: dict(p="tricipiti", sec=["delt_ant"], nota=N_TRI_WHOLE),
    162: dict(p="tricipiti", sec=["petto_basso", "delt_ant"], nota=N_TRI_WHOLE),
    # dorso
    101: dict(co=["gran_dorsale"], nota="Petto e dorsale lavorano insieme; l'EMG mostra di solito più gran pettorale. Solo il pulldown a braccia tese al cavo è un esercizio da dorsale."),
    # cerniera / stacchi / squat
    119: dict(p="gluteo_grande", sec=["erettori", "femorali", "vasti", "grande_adduttore", "trap_sup", "flessori_polso"], ev=X, nota=N_DEAD),
    120: dict(p="gluteo_grande", sec=["erettori", "trap_sup", "femorali", "flessori_polso"], ev=D, nota=N_DEAD),
    211: dict(nota="Con la trap bar lavorano più i quadricipiti e meno femorali ed erettori rispetto allo stacco classico (EMG); rimane un esercizio di anca e ginocchio insieme."),
    70: dict(p="femorali", sec=["gluteo_grande", "grande_adduttore", "erettori"], ev=D, nota=N_HINGE_REV),
    71: dict(p="femorali", sec=["gluteo_grande", "grande_adduttore", "erettori"], ev=D, nota=N_HINGE_REV),
    205: dict(p="femorali", sec=["gluteo_grande", "grande_adduttore", "erettori"], ev=D, nota=N_HINGE_REV),
    206: dict(p="femorali", sec=["gluteo_grande", "gluteo_medio"], ev=D, nota=N_HINGE_REV),
    58: dict(p="femorali", sec=["erettori", "gluteo_grande", "grande_adduttore"]),
    210: dict(p="femorali", sec=["gluteo_grande", "erettori"]),
    64: dict(ev=M), 196: dict(ev=M), 68: dict(ev=M), 72: dict(ev=M),
    74: dict(ev=D), 219: dict(ev=D),
    83: dict(ev=M), 235: dict(ev=M, nota="Da seduti il gastrocnemio quasi non lavora; il soleo però non cresce più che nel calf in piedi (Kinoshita 2023)."),
    # addome
    54: dict(p="addome", sec=["trasverso", "gluteo_grande", "delt_ant"], nota="Retto e obliqui sono entrambi molto attivi; il trasverso non si misura con EMG di superficie."),
    55: dict(ev=M),
    53: dict(sec=["obliqui", "gran_dorsale", "ileopsoas"]),
    249: dict(sec=["gluteo_medio", "femorali", "quadrato_lombi", "cuffia"]),
    52: dict(co=["ileopsoas"]), 175: dict(co=["ileopsoas"], nota=N_HIPFLEX_CO),
    176: dict(co=["ileopsoas"], nota=N_HIPFLEX_CO), 177: dict(co=["ileopsoas"], nota=N_HIPFLEX_CO),
}

# righe la cui attribuzione poggia su crescita misurata (risonanza/ecografia)
IMAGING = {28, 143, 40, 61, 64, 196, 68, 69, 72, 82, 86, 3, 73, 6, 30, 33, 83, 235}

# proposta di nuove varianti (non nel database)
NUOVI = [
    {"nome": "Pulley barra larga", "gruppo": "trapezio", "sotto_muscolo": "trap_medio", "co_principale": ["romboidi", "gran_dorsale"],
     "secondari": ["trap_inf", "delt_post", "delt_lat", "bicipiti"], "evidenza": D,
     "nota": "Gomiti larghi: trapezio (+17-19%) e deltoide laterale (+20%) lavorano di più che con presa stretta, dove il gran dorsale lavora il 24% in più (Padovan 2025, EMG ad alta densità)."},
]

CORPO_INTERO = {237, 238, 239, 240, 241, 242, 243, 245}


def grp_of(x):
    if x in GRP:
        return x
    return SUB2GRP[x]


REV8 = {
    57: dict(ev=X, sec=["femorali", "gluteo_grande"], nota="In uno studio con risonanza (Bourne 2017) un esercizio di estensione d'anca ha fatto crescere i femorali, soprattutto il capo lungo del bicipite femorale. L'EMG vede molto lavoro degli erettori soprattutto se la schiena si arrotonda: il muscolo principale dipende dall'esecuzione."),
    189: dict(ev=X, sec=["femorali", "gluteo_grande"], nota="In uno studio con risonanza (Bourne 2017) un esercizio di estensione d'anca ha fatto crescere i femorali, soprattutto il capo lungo del bicipite femorale. L'EMG vede molto lavoro degli erettori soprattutto se la schiena si arrotonda: il muscolo principale dipende dall'esecuzione."),
    219: dict(sec=["gluteo_piccolo", "gluteo_grande", "tfl"]),
    74: dict(nota="Nessuno studio EMG sulla macchina. Con il blocco nervoso (Hoch 2025) medio e piccolo gluteo producono la maggior parte della forza di abduzione, il grande gluteo circa metà, il tensore della fascia lata circa il 15% (solo ad anca flessa)."),
    137: dict(sec=["trap_inf", "delt_post"], nota="In piedi al cavo, braccia a Y: il deltoide laterale solleva il braccio, il trapezio basso ruota la scapola verso l'alto. Le prove EMG sul trapezio basso riguardano la Y da proni, non al cavo: attribuzione debole."),
    92: dict(sec=["delt_ant", "bicipiti"]),
    37: dict(sec=[]), 158: dict(sec=[]),
    # regola coerente: EMG da sola = al massimo moderata (il muscolo è certo, la misura no)
    50: dict(ev=M), 142: dict(ev=M), 172: dict(ev=M),
    # passo 8 (corpus critic): nuove fonti
    4: dict(ev=D, nota="Nessuno studio misura la porzione bassa (fascio addominale) del pettorale: l'attribuzione segue la direzione delle fibre (spinta dall'alto verso il basso). Inferenza anatomica."),
    7: dict(ev=D, nota="Il dip è un esercizio composto petto+tricipiti; l'EMG (McKenzie 2022) misura il tricipite ma non porzioni del pettorale. Fascio basso per direzione delle fibre: inferenza anatomica."),
    98: dict(ev=D, nota="Spinta verso il basso rispetto al busto, come la panca declinata. Nessuno studio misura la porzione bassa: inferenza anatomica."),
    87: dict(p="petto_medio", sec=["petto_basso", "tricipiti"], ev=X, nota="Coratella 2019: sulla declinata il fascio sternocostale lavora come sulla piana, il clavicolare e il deltoide anteriore meno. Nessuno studio misura una porzione bassa separata; altri studi non vedono differenze dalla piana."),
    63: dict(sec=["retto_femorale", "gluteo_grande", "grande_adduttore"], nota="Revisione sistematica EMG (Martín-Fuentes 2020): vasti più attivi, retto femorale poco sotto. In 8 settimane la leg press fa crescere di più il vasto laterale, la leg extension il retto femorale (2024)."),
    195: dict(sec=["retto_femorale", "gluteo_grande", "gluteo_medio"]),
    83: dict(nota="A ginocchio flesso il gastrocnemio lavora poco, quindi lavora soprattutto il soleo. Però in 12 settimane (risonanza, Kinoshita 2023) il soleo cresce in modo simile da seduti e in piedi: il calf seduto non dà più crescita del soleo."),
    235: dict(nota="Come il calf seduto: lavora soprattutto il soleo, ma il soleo non cresce più che col calf in piedi (Kinoshita 2023)."),
}
for _k, _v in REV8.items():
    REV.setdefault(_k, {}).update(_v)

# ---------------------------------------------------------------- secondo studio, priorità P1
# research/notes/final_report_exercise-muscle-audit-second-a83884.md, §8: errori di dati e righe
# gemelle incoerenti. Il numero della riga nel report è la chiave + 1.
N_P1_BIC = "Bicipite intero: nessuno studio separa la crescita del capo lungo da quella del capo breve (risonanza ed ecografia). "
N_P1_FRONTE = "Con il braccio davanti al busto (Scott, spider) cresce di più il brachiale (Kobayashi 2026, risonanza)."
N_P1_DIETRO = "Con il braccio dietro il busto il capo lungo lavora più allungato, ma la crescita dei due capi non è mai stata separata."
N_P1_GEMELLO = "Quadricipiti come la riga gemella «{}», per coerenza: il momento al ginocchio resta alto. Il grande gluteo lavora molto ed è il primo secondario (gli studi citati misurano solo la coscia)."
REV_P1 = {
    7: dict(p="petto", nota="Petto senza porzione: nessuno studio misura il fascio basso nel dip; la porzione bassa veniva solo dalla direzione delle fibre."),
    17: dict(sec=["grande_rotondo", "tri_lungo", "petto"], nota="Petto tra i secondari senza porzione. Stesso gesto del «Pulldown a braccia tese»: valutare se unirli."),
    30: dict(p="bicipiti", sec=CURL, ev=M, nota=N_P1_BIC + N_P1_DIETRO),
    31: dict(p="bicipiti", sec=CURL, ev=M, nota=N_P1_BIC + N_P1_DIETRO),
    149: dict(p="bicipiti", sec=CURL, ev=M, nota=N_P1_BIC + N_P1_DIETRO),
    32: dict(p="bicipiti", sec=CURL, ev=M, nota=N_P1_BIC + N_P1_FRONTE),
    33: dict(p="bicipiti", sec=CURL, ev=M, nota=N_P1_BIC + N_P1_FRONTE),
    150: dict(p="bicipiti", sec=CURL, ev=D, nota=N_P1_BIC + N_P1_FRONTE),
    42: dict(sec=["petto", "delt_ant"]),
    75: dict(p="vasti", sec=["gluteo_grande", "grande_adduttore", "gluteo_medio"], ev=D, nota=N_P1_GEMELLO.format("Kettlebell goblet lunge")),
    78: dict(p="vasti", sec=["gluteo_grande", "gluteo_medio", "grande_adduttore"], ev=D, nota=N_P1_GEMELLO.format("Step-up frontale alto")),
    203: dict(nota="Quasi uguale a «Step-up» (anche lui Quadricipiti): valutare se unirli."),
}
for _k, _v in REV_P1.items():
    REV.setdefault(_k, {}).update(_v)

# ---------------------------------------------------------------- secondo studio, priorità P2
# Correzioni sostenute da crescita misurata (§8 del report). Co-principale = 1 serie piena, come il principale.
# Le tre righe «incerte» (#68 sissy squat, #194 pendulum, #195 belt squat) restano come sono: mancano dati diretti.
N_P2_SQ = "Negli squat profondi con carico crescono anche grande gluteo e grande adduttore (risonanza: Kubo 2019, Plotkin 2023), quindi sono co-principali. Il retto femorale cresce poco: attraversa anca e ginocchio e negli esercizi multi-articolari lavora poco (Ema 2016)."
N_P2_PRESS = "In 12 settimane di leg press (risonanza, Kinoshita 2026) il grande gluteo cresce del 15% e il grande adduttore quanto il vasto laterale: sono co-principali. Il retto femorale quasi non cresce. La posizione dei piedi non cambia l'attività dei quadricipiti."
N_P2_EXT = "In 12 settimane di leg extension (risonanza, Kinoshita 2026) il retto femorale cresce del 13%, ma i vasti guadagnano più volume: sono co-principali. Lo schienale reclinato allunga il retto femorale."
N_P2_HT = "Il grande gluteo cresce come con lo squat (Plotkin 2023, risonanza). I vasti lavorano ma non crescono, quindi non sono secondari."
REV_P2 = {
    60: dict(co=["gluteo_grande", "grande_adduttore"], sec=[], nota=N_P2_SQ),
    61: dict(co=["gluteo_grande", "grande_adduttore"], sec=["erettori"], nota=N_P2_SQ + " Il soleo non ha prove di crescita."),
    62: dict(co=["gluteo_grande", "grande_adduttore"], sec=["erettori"], nota=N_P2_SQ + " Il retto dell'addome stabilizza il busto: non conta come secondario."),
    63: dict(co=["gluteo_grande", "grande_adduttore"], sec=[], nota=N_P2_PRESS),
    64: dict(co=["vasti"], sec=[], nota=N_P2_EXT),
    73: dict(sec=["femorali", "grande_adduttore"], nota=N_P2_HT),
    81: dict(co=["gluteo_grande", "grande_adduttore"], sec=["adduttore_lungo"], nota="Come lo squat: con la profondità crescono grande gluteo e grande adduttore (Kubo 2019, risonanza). Il passo largo aggiunge poco."),
    195: dict(co=["gluteo_grande", "grande_adduttore"], sec=["gluteo_medio"], nota=N_P2_PRESS),
    196: dict(co=["vasti"], sec=[], nota=N_P2_EXT),
    202: dict(sec=[], nota="Isometrico al ginocchio: lavorano soprattutto i vasti. Il retto femorale non ha prove di crescita qui."),
    213: dict(sec=["femorali", "grande_adduttore"], nota=N_P2_HT),
    214: dict(sec=["femorali", "grande_adduttore"], nota=N_P2_HT),
}
for _k, _v in REV_P2.items():
    REV.setdefault(_k, {}).update(_v)

# ---------------------------------------------------------------- secondo studio, priorità P3
# Correzioni da EMG, biomeccanica o anatomia (§8 del report): tutte di grado debole. Applicate le righe
# «da correggere» e tre «incerte» che sono solo pulizia dei dati (#97, #227, #228). Restano fuori le incerte che
# cambiano il muscolo principale (#5, #6, #58, #98, #190, #223, #224, #229), i co-principali «facoltativi»
# (solo EMG, senza crescita) e i nomi.
N_P3_STAB = "{} stabilizza soltanto, non produce il movimento: non conta come secondario."
N_P3_SQ = "Il soleo non ha prove di crescita né di lavoro rilevante nello squat."
N_P3_ADD = "Adduttori senza un capo prevalente: alla macchina, ai cavi e con l'elastico gli studi non separano i singoli adduttori."
REV_P3 = {
    28: dict(sec=["brachiale", "brachioradiale"], nota="La presa EZ semi-prona sposta un po' di lavoro verso il brachioradiale. " + N_P3_STAB.format("Il deltoide anteriore")),
    56: dict(sec=["trasverso", "retto_addome"], nota=N_P3_STAB.format("Il medio gluteo")),
    79: dict(sec=[], nota=N_P3_ADD + " " + N_P3_STAB.format("Il grande gluteo")),
    80: dict(p="adduttori", nota="Tutti gli adduttori lavorano, compreso il grande adduttore: un modello guidato dall'EMG mette il Copenhagen a leva lunga ai massimi per tutto il gruppo."),
    96: dict(sec=["delt_ant"], nota="Nessuno studio misura una porzione del petto in questo esercizio."),
    98: dict(p="petto_medio", sec=["tricipiti", "delt_ant", "dentato_ant"], nota="Con le mani rialzate la spinta è simile alla panca piana: nessuno studio misura una porzione bassa. Il dentato anteriore è molto attivo nel push-up inclinato (EMG)."),
    125: dict(sec=["trap_sup", "delt_ant"], nota="Con presa larga lavorano di più deltoide laterale e trapezio alto, meno il bicipite, che non conta come secondario."),
    127: dict(sec=["delt_lat", "tricipiti", "trap_sup"], nota="Come gli altri lenti sopra la testa: il trapezio alto ruota la scapola verso l'alto."),
    136: dict(sec=["trap_sup", "delt_ant"], nota="Con presa larga lavorano di più deltoide laterale e trapezio alto, meno il bicipite, che non conta come secondario."),
    137: dict(sec=["trap_inf", "delt_post", "dentato_ant"]),
    162: dict(sec=["petto", "delt_ant"], nota=N_TRI_WHOLE + " Petto tra i secondari senza porzione: nessuno studio misura il fascio basso nel dip."),
    173: dict(sec=["obliqui", "ileopsoas", "retto_femorale"]),
    180: dict(sec=["gluteo_medio", "quadrato_lombi", "trasverso"], nota="Il medio gluteo tiene il bacino sollevato di lato ed è il primo secondario. " + N_P3_STAB.format("Il retto dell'addome")),
    182: dict(sec=["obliqui", "trasverso", "ileopsoas"], nota="L'ileopsoas tiene le gambe sollevate mentre l'addome blocca il bacino."),
    190: dict(sec=["gluteo_grande", "grande_adduttore"]),
    191: dict(sec=["gluteo_grande", "grande_adduttore", "erettori"]),
    192: dict(sec=["gluteo_grande", "grande_adduttore", "erettori"]),
    200: dict(sec=["gluteo_grande", "grande_adduttore"]),
    226: dict(p="adduttori", sec=[], nota=N_P3_ADD),
    227: dict(p="adduttori", sec=[], nota=N_P3_ADD),
    236: dict(p="gastrocnemio", sec=[], nota="Saltelli sulle punte a ginocchia quasi tese: lavora soprattutto il gastrocnemio. Quadricipiti e glutei lavorano poco."),
}
for _k in (190, 191, 192, 200):
    REV_P3[_k]["nota"] = (REV.get(_k, {}).get("nota") or M_[_k][3] or "") + " " + N_P3_SQ
for _k, _v in REV_P3.items():
    REV.setdefault(_k, {}).update(_v)


# righe con etichetta senza capo e codice di un capo che ha la sua etichetta: l'etichetta segue il codice
ETICHETTA_CAPO = {v: k for k, v in VECCHIO.items() if v[1]}
CAPO_IN_ETICHETTA = {41}


def main():
    db = json.load(open(os.path.join(ROOT, "public", "esercizi.json"), encoding="utf-8"))
    ex = db["esercizi"]
    assert len(M_) == 250 and len(ex) >= 250, (len(ex), len(M_))
    ex = ex[:250]  # i successivi (es. multipower) prendono i muscoli dall’esercizio libero corrispondente in db_build.py (TAX_COME)
    labels = {g: l for g, l, _ in GRUPPI}
    sublabels = {s[0]: s[1] for _, _, subs in GRUPPI for s in subs}
    out, cambi = [], []
    for i, e in enumerate(ex):
        p, sec, ev, nota = M_[i]
        r = REV.get(i, {})
        p = r.get("p", p); sec = r.get("sec", sec); ev = r.get("ev", ev); nota = r.get("nota", nota)
        co = r.get("co", [])
        sec = [s for s in sec if s not in co]
        g = grp_of(p)
        for s in sec:
            grp_of(s)  # valida gli id
        sub = p if p not in GRP else None
        rec = {
            "nome": e["nome"], "muscolo_attuale": e.get("prima", e["muscolo"]),
            "gruppo": g, "sotto_muscolo": sub, "secondari": sec,
            "evidenza": ev,
            "tipo_evidenza": "imaging" if i in IMAGING else {F: "emg", M: "emg", D: "anatomia/biomeccanica", X: "misto"}[ev],
        }
        if co:
            for c in co:
                grp_of(c)
            rec["co_principale"] = co
        if i in CORPO_INTERO:
            rec["corpo_intero"] = True
        if nota:
            rec["nota"] = nota
        out.append(rec)
        orig = e.get("prima", e["muscolo"])  # etichetta originale, prima dei cambi già applicati
        og, osub = VECCHIO[orig]
        nuovo = labels[g] + (" › " + sublabels[sub] if sub else "")
        if og != g:
            cambi.append({"nome": e["nome"], "tipo": "gruppo", "da": orig, "a": nuovo, "evidenza": ev, "motivo": nota})
        elif osub and osub != sub:
            cambi.append({"nome": e["nome"], "tipo": "sotto_muscolo", "da": orig, "a": nuovo, "evidenza": ev, "motivo": nota})
        elif not osub and sub and (g, sub) in ETICHETTA_CAPO and i in CAPO_IN_ETICHETTA:
            cambi.append({"nome": e["nome"], "tipo": "sotto_muscolo", "da": orig, "a": nuovo, "evidenza": ev, "motivo": nota})
    tax = [{"id": g, "nome": l, "sotto_muscoli": [{"id": s, "nome": n, "anatomia": a} for s, n, a in subs]} for g, l, subs in GRUPPI]
    res = {
        "versione": 1,
        "nota": "PROPOSTA, non ancora applicata. Generato da tools/tassonomia_build.py. Evidenze nel report research/notes/final_report_muscle-taxonomy-exercise-emg-c4d762.md. evidenza: forte = crescita misurata (risonanza/ecografia); moderata = due-tre studi EMG concordi o un solo studio di imaging piccolo/estrapolato (l'EMG da sola non supera mai moderata); debole = un solo studio EMG, sola anatomia/biomeccanica o analogia con un esercizio studiato; discordante = prove in conflitto (prevale sugli altri livelli). secondari vuoto = esercizio di isolamento senza secondari rilevanti. sotto_muscolo null = nessuna porzione prevale in modo dimostrato. Un id in 'secondari' può essere un gruppo intero.",
        "gruppi": tax,
        "mappa_vecchie_etichette": {k: (labels[v[0]] + (" › " + sublabels[v[1]] if v[1] else "")) if v[0] else "(da assegnare esercizio per esercizio)" for k, v in VECCHIO.items()},
        "esercizi": out,
        "cambi": cambi,
        "proposte_nuovi_esercizi": NUOVI,
    }
    with open(os.path.join(ROOT, "tools", "tassonomia-muscoli.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    from collections import Counter
    print("esercizi:", len(out), "cambi:", len(cambi), Counter(c["tipo"] for c in cambi))
    print("evidenza:", Counter(r["evidenza"] for r in out))
    print("per gruppo:", Counter(r["gruppo"] for r in out))


if __name__ == "__main__":
    main()
