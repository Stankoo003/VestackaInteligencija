# Vestacka inteligencija - April 2025
# Elektronski fakultet u Nisu

# ============================================================
# ZADATAK 1 (10 poena)
# Implementirati MRV heuristiku za bojenje cvorova grafa
# sa cetiri boje (red, green, yellow, blue).
# Domen: domen = { 'cvor': ['red', 'green', ...], ... }
# Zabranjeno je koriscenje petlji (osim comprehension sintakse).
# ============================================================

def bojenje_mrv(graf, domen, dodela=None):
    if dodela is None:
        dodela = {}

    if len(dodela) == len(graf):
        return dodela

    # MRV: bira neobojeni cvor sa najmanjim domenom
    neobojeni = {v: domen[v] for v in graf if v not in dodela}
    cvor = min(neobojeni, key=lambda v: len(neobojeni[v]))

    # Boje vec obojenih suseda
    susedi_boje = {dodela[s] for s in graf[cvor] if s in dodela}
    validne_boje = [b for b in domen[cvor] if b not in susedi_boje]

    # Rekurzivno pokusava svaku validnu boju (bez petlje)
    rezultati = (bojenje_mrv(graf, domen, {**dodela, cvor: boja})
                 for boja in validne_boje)
    return next((r for r in rezultati if r is not None), None)


# ============================================================
# ZADATAK 2 (10 poena)
# Grad je usmeren tezinski graf (cvorovi=raskrsnice, grane=ulice).
# Funkcija najblizi_incident(graf, stanica, incidenti) koristi
# Dijkstrin algoritam da pronadje najblizi incident vatrogasnoj
# stanici i vraca putanju i ukupno vreme putovanja.
# ============================================================

import heapq

def najblizi_incident(graf, stanica, incidenti):
    # graf = { cvor: [(sused, vreme), ...], ... }
    rastojanja = {cvor: float('inf') for cvor in graf}
    rastojanja[stanica] = 0
    prethodnik = {cvor: None for cvor in graf}
    red = [(0, stanica)]
    poseceni = set()

    while red:
        dist, cvor = heapq.heappop(red)

        if cvor in poseceni:
            continue
        poseceni.add(cvor)

        if cvor in incidenti:
            put = []
            trenutni = cvor
            while trenutni is not None:
                put.append(trenutni)
                trenutni = prethodnik[trenutni]
            put.reverse()
            return put, dist

        for sused, vreme in graf.get(cvor, []):
            nova_dist = dist + vreme
            if nova_dist < rastojanja.get(sused, float('inf')):
                rastojanja[sused] = nova_dist
                prethodnik[sused] = cvor
                heapq.heappush(red, (nova_dist, sused))

    return [], float('inf')


# ============================================================
# MAIN - testiranje oba zadatka
# ============================================================

if __name__ == "__main__":

    # --- Test zadatka 1 ---
    print("=" * 40)
    print("ZADATAK 1 - bojenje_mrv(graf, domen)")
    print("=" * 40)

    graf_boje = {
        'A': ['B', 'C', 'D'],
        'B': ['A', 'C'],
        'C': ['A', 'B', 'D'],
        'D': ['A', 'C']
    }
    domen = {v: ['red', 'green', 'yellow', 'blue'] for v in graf_boje}

    resenje = bojenje_mrv(graf_boje, domen)
    if resenje:
        print("Pronadjeno bojenje:")
        for cvor, boja in sorted(resenje.items()):
            print(f"  {cvor} -> {boja}")
    else:
        print("Nema validnog bojenja.")

    # --- Test zadatka 2 ---
    print()
    print("=" * 40)
    print("ZADATAK 2 - najblizi_incident(graf, stanica, incidenti)")
    print("=" * 40)

    # Usmeren tezinski graf: cvor -> [(sused, vreme_min), ...]
    grad = {
        'Stanica':  [('A', 2), ('B', 8)],
        'A':        [('C', 3), ('D', 7)],
        'B':        [('D', 2), ('E', 5)],
        'C':        [('E', 4)],
        'D':        [('E', 1)],
        'E':        []
    }
    incidenti = ['C', 'E']
    stanica = 'Stanica'

    print(f"Vatrogasna stanica: {stanica}")
    print(f"Incidenti: {incidenti}")

    put, vreme = najblizi_incident(grad, stanica, incidenti)

    if put:
        print(f"Najblizi incident: {put[-1]}")
        print(f"Put: {' -> '.join(put)}")
        print(f"Vreme putovanja: {vreme} min")
    else:
        print("Nema dostupnog incidenta.")
