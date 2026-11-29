# przed uruchomieniem trzeba zainstalowac biblioteke psycopg2
# w wierszu polecen: 'pip install psycopg2-binary'
# psycopg2-binary to ta sama biblioteka co psycopg2, tylko juz skompilowana,
# wiec instaluje sie od razu, a w kodzie i tak piszemy 'import psycopg2'
# zwykle 'pip install psycopg2' wymaga kompilatora C i plikow PostgreSQL na komputerze,
# dlatego czesto konczy sie bledem instalacji


# funkcja pomocnicza, wypisuje w konsoli tytul aktualnego tematu
def linia_separatora(tytul='Pliki tekstowe'):
    print('='*60)
    print(f'{tytul:^60}')
    print('='*60)


# ============================================================
# 17. Wykorzystanie baz danych PostgreSQL
# ============================================================

linia_separatora(tytul='PostgreSQL')

# Serwer: PostgreSQL 18.6, uruchamia się razem z systemem

# Host: localhost
# Port: 5432
# Baza: szkolenie (pusta)
# Użytkownik: postgres
# Hasło: postgres

# Ustawienia regionalne: pl_PL.UTF-8 - polskie litery sortują się poprawnie, komunikaty serwera są po polsku

# do bazy Oracle sluzy biblioteka oracledb (dawniej cx_Oracle)

import psycopg2


# polaczenie z env
"""
import psycopg2
import os

# z zmiennych środowiskowych (bezpieczniejsze)
conn = psycopg2.connect(
    host=os.getenv("DB_HOST", "localhost"),
    database=os.getenv("DB_NAME", "moja_baza"),
    user=os.getenv("DB_USER", "moj_user"),
    password=os.getenv("DB_PASS", "moje_haslo")
)
"""


conn = psycopg2.connect(
    host="localhost",
    database="szkolenie",
    user="postgres",
    password="postgres",
    port=5432
)

# Tworzenie tabeli pracownicy
# IF NOT EXISTS, zeby ponowne uruchomienie nie dawalo bledu

with conn:
    with conn.cursor() as cur:
        cur.execute("""
        CREATE TABLE IF NOT EXISTS pracownicy (
                id SERIAL PRIMARY KEY,
                imie VARCHAR(50) NOT NULL,
                nazwisko VARCHAR(50) NOT NULL,
                email VARCHAR(100) UNIQUE,
                wiek INTEGER,
                stanowisko VARCHAR(100),
                pensja DECIMAL(10, 2),
                data_zatrudnienia DATE DEFAULT CURRENT_DATE
            )
        """)
        conn.commit()
        print('Tabela pracownicy gotowa')


# 17.1 - Utwórz tabelę zwierzeta dla małego zoo z kolumnami: id (SERIAL, klucz główny),
# imie (tekst do 50 znaków, wymagany), gatunek (tekst do 50 znaków, wymagany),
# wiek (liczba całkowita, w latach), waga (DECIMAL(7, 2), w kg) oraz drapieznik
# (BOOLEAN, domyślnie FALSE). Tabela ma się tworzyć tylko wtedy, gdy jeszcze nie istnieje.
# Po utworzeniu wypisz Tabela zwierzeta gotowa. Na tej tabeli robisz wszystkie kolejne zadania z tego działu,
# po kolei.
# Na koniec uruchom gotowy kod poniżej, który wstawi do tabeli 5 zwierząt (wstawianie danych omawiamy dalej).

with conn:
    with conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS zwierzeta (
                id SERIAL PRIMARY KEY,
                imie VARCHAR(50) NOT NULL,
                gatunek VARCHAR(50) NOT NULL,
                wiek INTEGER,
                waga DECIMAL(7, 2),
                drapieznik BOOLEAN DEFAULT FALSE
            )
        """)
        conn.commit()
        print('Tabela zwierzeta gotowa')

# gotowy kod z zadania, wstawia zwierzeta tylko gdy tabela jest pusta,
# zeby przy kolejnym uruchomieniu nie dodaly sie drugi raz
with conn:
    with conn.cursor() as cur:
        cur.execute("SELECT COUNT(*) FROM zwierzeta")
        if cur.fetchone()[0] == 0:
            cur.executemany(
                "INSERT INTO zwierzeta (imie, gatunek, wiek, waga, drapieznik) VALUES (%s, %s, %s, %s, %s)",
                [
                    ("Leon", "lew", 6, 190.50, True),
                    ("Bimba", "słoń", 12, 4200.00, False),
                    ("Pik", "pingwin", 3, 4.20, False),
                    ("Kieł", "wilk", 5, 45.00, True),
                    ("Hipcia", "hipopotam", 15, 1500.00, False),
                ]
            )


# pobieranie danych z uzyciem select
# SELECT * FROM pracownicy; # fetchall()

with conn:
    with conn.cursor() as cur:
        cur.execute("SELECT * FROM pracownicy")
        wszyscy = cur.fetchall()
        for wiersz in wszyscy:
            print(wiersz)

# pobieranie jednego pracownika # fetchone()

with conn:
    with conn.cursor() as cur:
        cur.execute("SELECT * FROM pracownicy WHERE id = 1")
        jeden = cur.fetchone()
        print(jeden) # None, jesli nie ma pracownika o id 1


linia_separatora(tytul='fetchmany')
# pobieranie limitu danych wierszy

with conn:
    with conn.cursor() as cur:
        cur.execute("SELECT * FROM pracownicy")
        trojka = cur.fetchmany(3)
        for wiersz in trojka:
            print(wiersz)


linia_separatora(tytul='SQL injection, parametry')

# NIE WOLNO TAK ROBIC, RYZYKO SQL INJECTION
# programista = 'Programista'
# with conn:
#     with conn.cursor() as cur:
#         cur.execute(f"select imie,nazwisko, pensja from pracownicy where stanowisko = '{programista}'")
#         wszyscy = cur.fetchall()
#         for wiersz in wszyscy:
#             print(wiersz)

programista = "Programista"
with conn:
    with conn.cursor() as cur:
        cur.execute(
            "select imie, nazwisko, pensja from pracownicy where stanowisko = %s",
            (programista,), # przecinek, bo parametry musza byc krotka
        )
        wszyscy = cur.fetchall()
        for wiersz in wszyscy:
            print(wiersz)

linia_separatora(tytul='Warunki AND, wiele parametrow')

wiek = 25
pensja = 5000
with conn:
    with conn.cursor() as cur:
        cur.execute(
            "select * from pracownicy where wiek > %s and pensja > %s",
            (wiek,pensja),
        )
        wszyscy = cur.fetchall()
        for wiersz in wszyscy:
            print(wiersz)


linia_separatora(tytul='Like')
email = '%@gmail.com'
with conn:
    with conn.cursor() as cur:
        cur.execute(
            "select imie,email from pracownicy where email like %s",
            (email,),
        )
        wszyscy = cur.fetchall()
        for wiersz in wszyscy:
            print(wiersz)


linia_separatora(tytul='ORDER BY')

with conn:
    with conn.cursor() as cur:
        cur.execute(
            "select imie,pensja from pracownicy ORDER BY pensja DESC LIMIT 2")
        print('Top 2 najlepiej zarabiajacych:')
        for imie,pensja in cur.fetchall():
            print(f' {imie}: {pensja} zl')


linia_separatora(tytul='DICT')

from psycopg2.extras import DictCursor

with conn:
    with conn.cursor(cursor_factory=DictCursor) as cur:
        cur.execute(
            "select * from pracownicy")
        for wiersz in cur.fetchall():
            print(f"{wiersz['imie']} {wiersz['nazwisko']} {wiersz['pensja']}")


# 17.2 - Pobierz z tabeli zwierzeta imię, gatunek i wagę wszystkich drapieżników, posortowane od najcięższego.
# Wartość dla kolumny drapieznik przekaż jako parametr %s. Każde zwierzę wypisz w formacie Leon (lew): 190.50 kg.

with conn:
    with conn.cursor() as cur:
        cur.execute(
            "SELECT imie, gatunek, waga FROM zwierzeta WHERE drapieznik = %s ORDER BY waga DESC",
            (True,),
        )
        for imie,gatunek,waga in cur.fetchall():
            print(f'{imie} ({gatunek}): {waga} kg')

# Leon (lew): 190.50 kg
# Kieł (wilk): 45.00 kg


linia_separatora(tytul='Insert jednego wiersza')

# odkomentuj i uruchom raz, zeby dodac dane do tabeli pracownicy
# with conn sam robi commit na koncu bloku, conn.commit() jest tu dla jasnosci

# with conn:
#     with conn.cursor() as cur:
#         cur.execute(
#             """INSERT INTO pracownicy (imie, nazwisko, email, wiek, stanowisko, pensja)
#                 VALUES (%s, %s, %s, %s, %s, %s)""",
#                 ('Janek', 'Abramski', 'janek@mail.com', 22, 'Sprzedawca', 10000)
#             )
#         conn.commit()
#         print(f'Dodano wierszy: {cur.rowcount}')


linia_separatora(tytul='Insert z RETURNING')

# with conn:
#     with conn.cursor() as cur:
#         cur.execute(
#             """INSERT INTO pracownicy (imie, nazwisko, email, wiek, stanowisko, pensja)
#                 VALUES (%s, %s, %s, %s, %s, %s)
#                 RETURNING id, imie, nazwisko""",
#                 ('Kamil', 'Poreba', 'kamil@mail.com', 19, 'Pomoc', 3000)
#             )
#         nowy = cur.fetchone()
#         conn.commit()
#         print(f'Dodano: ID:{nowy[0]}, {nowy[1]} {nowy[2]}')


linia_separatora(tytul='Wstawianie wielu wierszy executemany()')

nowi = [
    ("Kasia", "Wiśniewska", "kasia@mail.com", 25, "Designer", 7000),
    ("Bartek", "Zieliński", "bartek@mail.com", 35, "DevOps", 11000),
    ("Zofia", "Dąbrowska", "zofia@mail.com", 27, "Analityk", 7500),
]

# with conn:
#     with conn.cursor() as cur:
#         cur.executemany(
#             """INSERT INTO pracownicy (imie, nazwisko, email, wiek, stanowisko, pensja)
#                 VALUES (%s, %s, %s, %s, %s, %s)""",
#                 nowi
#             )
#         conn.commit()
#         print(f'Dodano wierszy: {cur.rowcount}')

# 17.3 - Do zoo przyjechał nowy mieszkaniec: ("Rysio", "ryś", 4, 22.50, True).
# Dodaj go do tabeli zwierzeta. Użyj parametrów %s i RETURNING,
# żeby od razu pobrać ID nowego wiersza. Wypisz Witamy w zoo: Rysio, ID = ....

with conn:
    with conn.cursor() as cur:
        cur.execute(
            """INSERT INTO zwierzeta (imie, gatunek, wiek, waga, drapieznik)
                VALUES (%s, %s, %s, %s, %s)
                RETURNING id, imie""",
            ("Rysio", "ryś", 4, 22.50, True),
        )
        nowe = cur.fetchone()
        conn.commit()
        print(f'Witamy w zoo: {nowe[1]}, ID = {nowe[0]}') # Witamy w zoo: Rysio, ID = 6


linia_separatora(tytul='update')
# UPDATE - zmiana danych
# wyniki w komentarzach sa z bazy z zajec, na pustej tabeli bedzie 0

with conn:
    with conn.cursor() as cur:
        cur.execute(
            "update pracownicy set pensja = %s where id = %s",
            (13000,15),
        )
        conn.commit()
        print(f'Zaktualizowano {cur.rowcount}') # Zaktualizowano 1


with conn:
    with conn.cursor() as cur:
        cur.execute(
            "update pracownicy set pensja = pensja * 1.10 where stanowisko = %s",
            ("Programista",),
        )
        conn.commit()
        print(f'Zaktualizowano {cur.rowcount}') # Zaktualizowano 3

# 17.4 - Po zimie zwierzęta, które nie są drapieżnikami, przytyły o 10%. Zwiększ ich wagę w tabeli zwierzeta.
# Wartość dla kolumny drapieznik przekaż jako parametr %s. Wypisz, ilu zwierząt dotyczyła zmiana.

with conn:
    with conn.cursor() as cur:
        cur.execute(
            "UPDATE zwierzeta SET waga = waga * 1.10 WHERE drapieznik = %s",
            (False,),
        )
        conn.commit()
        print(f'Zaktualizowano wage {cur.rowcount} zwierzat') # Zaktualizowano wage 3 zwierzat


linia_separatora(tytul='DELETE')
# DELETE

# with conn:
#     with conn.cursor() as cur:
#         cur.execute(
#             "DELETE FROM pracownicy WHERE id = %s",
#             (15,),
#         )
#         conn.commit()
#         print(f'Usunieto: {cur.rowcount}')


# with conn:
#     with conn.cursor() as cur:
#         cur.execute(
#             "DELETE FROM pracownicy WHERE wiek > %s",
#             (24,),
#         )
#         conn.commit()
#         print(f'Usunieto: {cur.rowcount}')

# 17.5 - Zoo przekazało do innego ogrodu wszystkie zwierzęta starsze niż 10 lat. Usuń je z tabeli zwierzeta.
# Wiek przekaż jako parametr %s. Wypisz, ile zwierząt usunięto.

with conn:
    with conn.cursor() as cur:
        cur.execute(
            "DELETE FROM zwierzeta WHERE wiek > %s",
            (10,),
        )
        conn.commit()
        print(f'Usunieto {cur.rowcount} zwierzat') # Usunieto 2 zwierzat


linia_separatora(tytul='DDL')

# DDL (Data Definition Language), operacje na strukturze bazy: tworzenie, zmiana i usuwanie tabel

# Tworzenie tabeli

# with conn:
#     with conn.cursor() as cur:
#         cur.execute("""
#         CREATE TABLE pracownicy_dzial (
#                 id SERIAL PRIMARY KEY,
#                 imie VARCHAR(50) NOT NULL,
#                 nazwisko VARCHAR(50) NOT NULL,
#                 email VARCHAR(100) UNIQUE,
#                 wiek INTEGER,
#                 stanowisko VARCHAR(100),
#                 pensja DECIMAL(10, 2),
#                 data_zatrudnienia DATE DEFAULT CURRENT_DATE
#             )
#         """)
#         conn.commit()
#         print('Tabela utworzona')


# dodanie kolumny
with conn:
    with conn.cursor() as cur:
        cur.execute("alter table pracownicy add column if not exists dodana_kol VARCHAR(100) default 'CZLOWIEK'")
        conn.commit()

with conn:
    with conn.cursor() as cur:
        cur.execute("alter table pracownicy add column if not exists dodana_dwa_razy VARCHAR(100) default 'CZLOWIEK'")
        conn.commit()

# usuniecie kolumny
with conn:
    with conn.cursor() as cur:
        cur.execute("alter table pracownicy drop column if exists dodana_dwa_razy")
        conn.commit()

# zmiana nazwy kolumny
# przy drugim uruchomieniu kolumna ramen juz istnieje, dlatego try
try:
    with conn:
        with conn.cursor() as cur:
            cur.execute("alter table pracownicy rename column dodana_kol to ramen")
            conn.commit()
except psycopg2.errors.DuplicateColumn:
    print('Kolumna ramen juz istnieje')

# 17.6 - Każde zwierzę dostaje opiekuna. Dodaj do tabeli zwierzeta nową kolumnę opiekun (tekst do 100 znaków)
# tak, żeby ponowne uruchomienie nie wywołało błędu. Następnie wypisz wszystkie kolumny tabeli z ich typami,
# pobierając je z information_schema.columns, w kolejności z tabeli.

with conn:
    with conn.cursor() as cur:
        cur.execute("ALTER TABLE zwierzeta ADD COLUMN IF NOT EXISTS opiekun VARCHAR(100)")
        conn.commit()
        print('Dodano kolumne opiekun')

with conn:
    with conn.cursor() as cur:
        cur.execute(
            """SELECT column_name, data_type FROM information_schema.columns
                WHERE table_name = %s ORDER BY ordinal_position""",
            ("zwierzeta",),
        )
        for nazwa,typ in cur.fetchall():
            print(f'{nazwa}: {typ}')

# id: integer
# imie: character varying
# gatunek: character varying
# wiek: integer
# waga: numeric
# drapieznik: boolean
# opiekun: character varying


conn.close() # zamyka polaczenie z baza
