# Vestacka inteligencija - Oktobar 2025
# Elektronski fakultet u Nisu

# ============================================================
# ZADATAK 1 (10 poena)
# Dat je niz A duzine N koji predstavlja stanja prekidaca,
# gde je svaki element True (ukljucen) ili False (iskljucen).
# Kreirati novi niz B: ignorisati False vrednosti,
# svaki uzastopni podniz True vrednosti zameniti sa:
#   1 - ako podniz ima paran broj elemenata
#   2 - ako podniz ima neparan broj elemenata
# ============================================================

def stanja_prekidaca(A):
    B = []
    i = 0
    while i < len(A):
        if not A[i]:
            i += 1
        else:
            broj = 0
            while i < len(A) and A[i]:
                broj += 1
                i += 1
            B.append(1 if broj % 2 == 0 else 2)
    return B


# ============================================================
# ZADATAK 2 (10 poena)
# Platformska igra na ostrvima. Igrac polazi sa startnog ostrva
# i zeli da stigne do ciljnog. Na svakom ostrvu bira let ka
# najblizem neposecenom ostrvu (po distanci do cilja).
# Ako su svi susedi poseceni, vraca se na prethodno ostrvo.
# Pronaci put i broj nepotrebnih letova.
# ============================================================

def pronadji_put_ostrva(graf, distance, start, cilj):
    # graf[ostrvo] = lista susednih ostrva
    # distance[ostrvo] = rastojanje ostrva do ciljnog ostrva
    posecena = set()
    put = [start]
    posecena.add(start)
    ukupno_letova = 0

    while put[-1] != cilj:
        trenutno = put[-1]
        susedi = graf[trenutno]

        neposeceni = [s for s in susedi if s not in posecena]

        if neposeceni:
            sledece = min(neposeceni, key=lambda s: distance[s])
            posecena.add(sledece)
            put.append(sledece)
            ukupno_letova += 1
        else:
            put.pop()
            ukupno_letova += 1
            if not put:
                print("Nema puta do ciljnog ostrva!")
                return [], 0

    nepotrebni_letovi = ukupno_letova - (len(put) - 1)
    return put, nepotrebni_letovi


# ============================================================
# MAIN - testiranje oba zadatka
# ============================================================

if __name__ == "__main__":

    # --- Test zadatka 1 ---
    print("=" * 40)
    print("ZADATAK 1 - stanja_prekidaca(A)")
    print("=" * 40)

    A1 = [True, True, False, True, True, True, False, True]
    print(f"A = {A1}")
    print(f"B = {stanja_prekidaca(A1)}")  # [1, 2, 2]

    A2 = [False, True, False, True, True, False, True, True, True, True]
    print(f"A = {A2}")
    print(f"B = {stanja_prekidaca(A2)}")  # [2, 1, 1]

    A3 = [True, True, True, True, True]
    print(f"A = {A3}")
    print(f"B = {stanja_prekidaca(A3)}")  # [2]

    # --- Test zadatka 2 ---
    print()
    print("=" * 40)
    print("ZADATAK 2 - Pronalazenje puta na ostrvima")
    print("=" * 40)

    # Graf ostrva: C je zaslepljujuce blisko cilju ali je slep krak
    # A - B - C (slep krak, d=1)
    #     |
    #     D - E (cilj, d=0)
    graf = {
        'A': ['B'],
        'B': ['A', 'C', 'D'],
        'C': ['B'],
        'D': ['B', 'E'],
        'E': ['D']
    }

    # Rastojanje svakog ostrva do ciljnog ostrva E
    distance = {
        'A': 4,
        'B': 3,
        'C': 1,
        'D': 2,
        'E': 0
    }

    start = 'A'
    cilj = 'E'

    print(f"Start: {start}, Cilj: {cilj}")
    put, nepotrebni = pronadji_put_ostrva(graf, distance, start, cilj)

    if put:
        print(f"Put ({len(put)} ostrva): {' -> '.join(put)}")
        print(f"Nepotrebnih letova: {nepotrebni}")
    else:
        print("Put nije pronadjen.")
