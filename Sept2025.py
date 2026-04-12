# Vestacka inteligencija - Septembar 2025
# Elektronski fakultet u Nisu

# ============================================================
# ZADATAK 1 (10 poena)
# Ucenici su radili kviz sa 10 pitanja. Lista ucenika sadrzi
# redni broj, ime, prezime, odeljenje i listu odgovora.
# Svaki odgovor ima redni broj, identifikator pitanja i bodove.
# Funkcija statistika(ucenici) vraca listu sa jednim elementom
# po pitanju: (id_pitanja, tacni, netacni, procenat_uspesnosti)
# ============================================================

def statistika(ucenici):
    odgovori = [o for u in ucenici for o in u['odgovori']]
    ids = {o['id'] for o in odgovori}

    def stats(pid):
        tacni = sum(1 for o in odgovori if o['id'] == pid and o['bodovi'] > 0)
        ukupno = sum(1 for o in odgovori if o['id'] == pid)
        return (pid, tacni, ukupno - tacni, round(tacni / ukupno * 100, 2))

    return [stats(pid) for pid in ids]


# ============================================================
# ZADATAK 2 (10 poena)
# Mapa grada je matrica: 0=ulica, 1=objekat, 2=izlaz iz grada.
# Funkcija putevi(mapa, pozicija) vraca broj razlicitih puteva
# kojima se moze izaci iz grada koristeci DFS sa backtrackingom.
# ============================================================

from functools import reduce

def putevi(mapa, pozicija):
    redovi = len(mapa)
    kolone = len(mapa[0])
    smerovi = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # gore, dole, levo, desno

    def dfs(red, kol, posecena):
        if mapa[red][kol] == 2:
            return 1

        susedi = [(red + dr, kol + dk) for dr, dk in smerovi
                  if 0 <= red + dr < redovi and 0 <= kol + dk < kolone
                  and (red + dr, kol + dk) not in posecena
                  and mapa[red + dr][kol + dk] != 1]

        def broji(acc, s):
            posecena.add(s)
            res = acc + dfs(s[0], s[1], posecena)
            posecena.remove(s)
            return res

        return reduce(broji, susedi, 0)

    start_red, start_kol = pozicija
    posecena = {(start_red, start_kol)}
    return dfs(start_red, start_kol, posecena)


# ============================================================
# MAIN - testiranje oba zadatka
# ============================================================

if __name__ == "__main__":

    # --- Test zadatka 1 ---
    print("=" * 40)
    print("ZADATAK 1 - statistika(ucenici)")
    print("=" * 40)

    ucenici = [
        {
            'rb': 1, 'ime': 'Marko', 'prezime': 'Markovic', 'odeljenje': '1A',
            'odgovori': [
                {'rb': 1,  'id': 'P1',  'bodovi': 1},
                {'rb': 2,  'id': 'P2',  'bodovi': 0},
                {'rb': 3,  'id': 'P3',  'bodovi': 1},
                {'rb': 4,  'id': 'P4',  'bodovi': 1},
                {'rb': 5,  'id': 'P5',  'bodovi': 0},
                {'rb': 6,  'id': 'P6',  'bodovi': 1},
                {'rb': 7,  'id': 'P7',  'bodovi': 0},
                {'rb': 8,  'id': 'P8',  'bodovi': 1},
                {'rb': 9,  'id': 'P9',  'bodovi': 1},
                {'rb': 10, 'id': 'P10', 'bodovi': 0},
            ]
        },
        {
            'rb': 2, 'ime': 'Ana', 'prezime': 'Anic', 'odeljenje': '1A',
            'odgovori': [
                {'rb': 1,  'id': 'P5',  'bodovi': 1},
                {'rb': 2,  'id': 'P3',  'bodovi': 1},
                {'rb': 3,  'id': 'P7',  'bodovi': 1},
                {'rb': 4,  'id': 'P1',  'bodovi': 0},
                {'rb': 5,  'id': 'P9',  'bodovi': 1},
                {'rb': 6,  'id': 'P2',  'bodovi': 1},
                {'rb': 7,  'id': 'P10', 'bodovi': 0},
                {'rb': 8,  'id': 'P6',  'bodovi': 1},
                {'rb': 9,  'id': 'P4',  'bodovi': 0},
                {'rb': 10, 'id': 'P8',  'bodovi': 1},
            ]
        },
        {
            'rb': 3, 'ime': 'Jovana', 'prezime': 'Jovanovic', 'odeljenje': '1B',
            'odgovori': [
                {'rb': 1,  'id': 'P8',  'bodovi': 0},
                {'rb': 2,  'id': 'P4',  'bodovi': 1},
                {'rb': 3,  'id': 'P10', 'bodovi': 1},
                {'rb': 4,  'id': 'P2',  'bodovi': 1},
                {'rb': 5,  'id': 'P6',  'bodovi': 0},
                {'rb': 6,  'id': 'P1',  'bodovi': 1},
                {'rb': 7,  'id': 'P3',  'bodovi': 0},
                {'rb': 8,  'id': 'P9',  'bodovi': 1},
                {'rb': 9,  'id': 'P5',  'bodovi': 1},
                {'rb': 10, 'id': 'P7',  'bodovi': 0},
            ]
        },
        {
            'rb': 4, 'ime': 'Nikola', 'prezime': 'Nikolic', 'odeljenje': '1B',
            'odgovori': [
                {'rb': 1,  'id': 'P6',  'bodovi': 1},
                {'rb': 2,  'id': 'P9',  'bodovi': 0},
                {'rb': 3,  'id': 'P2',  'bodovi': 1},
                {'rb': 4,  'id': 'P7',  'bodovi': 1},
                {'rb': 5,  'id': 'P1',  'bodovi': 1},
                {'rb': 6,  'id': 'P10', 'bodovi': 1},
                {'rb': 7,  'id': 'P4',  'bodovi': 1},
                {'rb': 8,  'id': 'P5',  'bodovi': 0},
                {'rb': 9,  'id': 'P3',  'bodovi': 1},
                {'rb': 10, 'id': 'P8',  'bodovi': 0},
            ]
        },
    ]

    rezultat = statistika(ucenici)
    for r in rezultat:
        print(f"  Pitanje {r[0]}: tacnih={r[1]}, netacnih={r[2]}, uspesnost={r[3]}%")

    # --- Test zadatka 2 ---
    print()
    print("=" * 40)
    print("ZADATAK 2 - putevi(mapa, pozicija)")
    print("=" * 40)

    # 0=ulica, 1=objekat, 2=izlaz
    mapa = [
        [2, 0, 1, 0],
        [0, 0, 1, 0],
        [1, 0, 0, 0],
        [0, 1, 0, 2],
    ]

    pozicija = (1, 1)

    print(f"Mapa ({len(mapa)} x {len(mapa[0])}):")
    for red in mapa:
        print("  ", red)
    print(f"Pozicija: {pozicija}")

    broj_puteva = putevi(mapa, pozicija)
    print(f"Broj razlicitih puteva do izlaza: {broj_puteva}")
