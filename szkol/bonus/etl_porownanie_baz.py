# etl + porownanie bazy przed i po wdrozeniu --> bonus do punktu 17 (postgres, psycopg2)

# etl --> extract, transform, load --> wyciagnij, przerob, zaladuj
# bierzemy dane ze zrodla, poprawiamy je, odrzucamy zle wiersze i wrzucamy do innej bazy
# nasz konwerter to tez taki maly etl, tylko zapisuje do csv

# jak to wyglada w pracy:
# 1. przed wdrozeniem ladujemy dane do bazy dev (funkcja etl) i tam testujemy zmiany
# 2. wdrazamy zmiany (nowa kolumna, migracja itd)
# 3. po wdrozeniu porownujemy dane (funkcja porownaj) --> czy nic nie zginelo i nic sie nie zmienilo

# UWAGA: etl zapisuje do bazy --> docelowo zawsze dev albo test, NIGDY produkcja
# porownaj to same SELECT-y, niczego nie zmienia

import psycopg2


def etl(conn_zrodlo, conn_cel):
    # extract --> wszystko z tabeli pracownicy w zrodle
    with conn_zrodlo.cursor() as cur:
        cur.execute("SELECT id, imie, nazwisko, email, wiek, stanowisko, pensja, data_zatrudnienia FROM pracownicy ORDER BY id")
        wiersze = cur.fetchall()

    # transform --> bez maila wywalamy, imie i nazwisko bez spacji i z duzej litery
    dobre = []
    for nr, imie, nazwisko, email, wiek, stanowisko, pensja, data in wiersze:
        if email is None:
            continue
        imie = imie.strip().title()
        nazwisko = nazwisko.strip().title()
        dobre.append((nr, imie, nazwisko, email, wiek, stanowisko, pensja, data))

    # load --> wrzucamy do bazy docelowej
    # ON CONFLICT (id) DO NOTHING --> jak wiersz o tym id juz jest, pomija go zamiast bledu
    with conn_cel:
        with conn_cel.cursor() as cur:
            cur.executemany(
                """INSERT INTO pracownicy (id, imie, nazwisko, email, wiek, stanowisko, pensja, data_zatrudnienia)
                   VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                   ON CONFLICT (id) DO NOTHING""",
                dobre
            )
            # wstawialismy id recznie, wiec licznik SERIAL sie nie ruszyl
            # ustawiamy go na najwieksze id, inaczej zwykly INSERT bez id da blad duplicate key
            cur.execute("SELECT setval('pracownicy_id_seq', (SELECT MAX(id) FROM pracownicy))")

    print("etl: wyciagnieto", len(wiersze), "zaladowano", len(dobre), "odrzucono", len(wiersze) - len(dobre))


def pobierz(conn):
    # slownik id --> caly wiersz
    with conn.cursor() as cur:
        cur.execute("SELECT id, imie, nazwisko, email, wiek, stanowisko, pensja, data_zatrudnienia FROM pracownicy ORDER BY id")
        dane = {}
        for wiersz in cur.fetchall():
            dane[wiersz[0]] = wiersz
        return dane


def porownaj(conn_a, conn_b):
    a = pobierz(conn_a)
    b = pobierz(conn_b)

    print("przed:", len(a), "wierszy, po:", len(b), "wierszy")

    # zbiory z punktu 10 --> - to roznica, & to czesc wspolna
    zniknely = a.keys() - b.keys()
    nowe = b.keys() - a.keys()
    zmienione = []
    for nr in a.keys() & b.keys():
        if a[nr] != b[nr]:
            zmienione.append(nr)

    print("zniknely id:", sorted(zniknely))
    print("nowe id:", sorted(nowe))
    print("zmienione id:", sorted(zmienione))


# zrodlo --> skad bierzemy dane, dev --> baza testowa, do ktorej ladujemy
# w obu musi byc tabela pracownicy z punktu 17, w dev moze byc pusta
conn_zrodlo = psycopg2.connect(host="localhost", database="baza_zrodlo", user="moj_user", password="moje_haslo")
conn_dev = psycopg2.connect(host="localhost", database="baza_dev", user="moj_user", password="moje_haslo")

# 1. ladujemy dane do dev
etl(conn_zrodlo, conn_dev)

# 2. tu bylyby zmiany / wdrozenie na dev

# 3. porownujemy zrodlo z dev
porownaj(conn_zrodlo, conn_dev)

conn_zrodlo.close()
conn_dev.close()

# przykladowy wynik:
# etl: wyciagnieto 10 zaladowano 9 odrzucono 1
# przed: 10 wierszy, po: 9 wierszy
# zniknely id: [7]        --> ten bez maila, odrzucony w etl
# nowe id: []
# zmienione id: [1, 3]    --> poprawione imie albo nazwisko

# przy duzych tabelach najpierw porownuje sie samo SELECT COUNT(*) FROM pracownicy,
# a cale wiersze dopiero jak liczby sie nie zgadzaja
