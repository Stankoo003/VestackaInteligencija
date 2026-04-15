

def statistika(ucenici):
    odgovori = [o for u in ucenici for o in u['odgovori']]
    # prvo o je ono sto stavljamo u listu
    # zatim u je svaki ucenik iz liste ucenici
    # i o je svaki odgovor iz liste odgovori
    # maltene zamisli kao da je o | u pa o 
    ids = {o['id'] for o in odgovori} ## znaci sta izvlacim, izvlacim id od ovoga
    # ovo je set usta ga jebem jer ima {}

    def stats(pid):
        tacni = sum(1 for o in odgovori if o['id'] == pid and o['bodovi'] > 0)
        ukupno = sum(1 for o in odgovori if o['id'] == pid)
        ## ahaa prolazi kroz sve odgovore i broji samo one koji su tim prosledjenim pidom.
        return (pid, tacni, ukupno - tacni, round(tacni / ukupno * 100, 2))
    return [stats(pid) for pid in ids]


from functools import reduce

def putevi(mapa, pozaicija):
    redovi = len(mapa)
    kolone = len(mapa[0]) # mapa je prvi red.
    smerovi = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    def dfs(red,kol,posecena):
        if mapa[red][kol] == 2:
            return 1 # nadjen je izlaz iz grada.
        susedi = 
        


if __name__ == "__main__":

    print("="*40)
    print("ZADATAK 1 - statistika ucenici")
    print("="*40)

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
    