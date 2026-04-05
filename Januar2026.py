# Vestacka inteligencija - Januarski ispitni rok 2026
# Elektronski fakultet u Nisu

# ============================================================
# ZADATAK 1 (10 poena)
# Funkcija prebroji(text, limit) vraca listu karaktera koji
# se u stringu pojavljuju vise od limit puta.
# Zabranjene su petlje (osim list comprehension).
# ============================================================

def prebroji(text, limit):
    jedinstveni = set(text)
    rezultat = [ch for ch in jedinstveni if text.count(ch) > limit]
    return sorted(rezultat)


# ============================================================
# ZADATAK 2 (10 poena)
# Igra na 2D tabli pravougaonog oblika.
# Igrac krece od (px, py) i zeli da stigne do blaga (bx, by).
# Moze se pomerati u 8 smerova (horizontalno, vertikalno, dijagonalno).
# Neka polja nisu pristupacna (planine/kanjoni).
# Taktika: uvek bira polje koje "izgleda najblize" blagu,
# proverava da li je pristupacno, pamti posecena/proverena polja.
# ============================================================

import math

def da_je_pristupacno(x, y, tabla):
    if 0 <= x < len(tabla[0]) and 0 <= y < len(tabla): # ako je u granicama 
        return tabla[y][x] == 0 # proveri da li je pristupacno (0 = pristupacno, 1 = nepristupacno)
    return False # ako nije u granicama, nije pristupacno


def rastojanje(x1, y1, x2, y2):
    return math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2) # euklidsko rastojanje, razlika koordinata x2-x1 i y2-y1


def pronadji_put(tabla, px, py, bx, by):
    redovi = len(tabla) # broj redova
    kolone = len(tabla[0]) # broj kolona

    # 8 smerova: gore, dole, levo, desno i 4 dijagonale
    smerovi = [(-1, -1), (-1, 0), (-1, 1),
               (0, -1),          (0, 1),
               (1, -1),  (1, 0), (1, 1)]

    posecena = set() #prazna lista elemenata koji se ne ponavljaju
    posecena.add((px, py))
    put = [(px, py)]

    trenutno_x, trenutno_y = px, py

    while (trenutno_x, trenutno_y) != (bx, by):
        susedi = []
        for dx, dy in smerovi:
            nx, ny = trenutno_x + dx, trenutno_y + dy
            if 0 <= nx < kolone and 0 <= ny < redovi:
                if (nx, ny) not in posecena:
                    susedi.append((nx, ny))

        # Sortiramo susede po rastojanju do blaga (najblizi prvi)
        susedi.sort(key=lambda p: rastojanje(p[0], p[1], bx, by))

        pronadjeno = False
        for (nx, ny) in susedi:
            posecena.add((nx, ny))
            if da_je_pristupacno(nx, ny, tabla):
                trenutno_x, trenutno_y = nx, ny
                put.append((nx, ny))
                pronadjeno = True
                break

        if not pronadjeno:
            # Nema dostupnog suseda - vracamo se korak nazad (backtracking)
            if len(put) > 1:
                put.pop()
                trenutno_x, trenutno_y = put[-1]
            else:
                print("Nema puta do blaga!")
                return []

    return put


# ============================================================
# MAIN - testiranje oba zadatka
# ============================================================

if __name__ == "__main__":

    # --- Test zadatka 1 ---
    print("=" * 40)
    print("ZADATAK 1 - prebroji(text, limit)")
    print("=" * 40)

    print(f'prebroji("aabcdd", 1)    = {prebroji("aabcdd", 1)}')
    print(f'prebroji("abacaddda", 3) = {prebroji("abacaddda", 3)}')
    print(f'prebroji("hello", 1)     = {prebroji("hello", 1)}')
    print(f'prebroji("aabbcc", 0)    = {prebroji("aabbcc", 0)}')

    # --- Test zadatka 2 ---
    print()
    print("=" * 40)
    print("ZADATAK 2 - Pronalazenje puta do blaga")
    print("=" * 40)

    # 0 = slobodno polje, 1 = planina/kanjon (nepristupacno)
    tabla = [
        [0, 0, 0, 1, 0, 0],
        [0, 1, 0, 1, 0, 0],
        [0, 1, 0, 0, 0, 1],
        [0, 0, 0, 1, 0, 0],
        [1, 1, 0, 0, 0, 0],
    ]

    start_x, start_y = 0, 0
    blago_x, blago_y = 5, 4

    print(f"Tabla ({len(tabla)} x {len(tabla[0])}):")
    for red in tabla:
        print("  ", red)
    print(f"Start: ({start_x}, {start_y})")
    print(f"Blago: ({blago_x}, {blago_y})")

    put = pronadji_put(tabla, start_x, start_y, blago_x, blago_y)

    if put:
        print(f"Pronadjen put ({len(put)} koraka):")
        print("  ", " -> ".join(str(p) for p in put))
    else:
        print("Put nije pronadjen.")
