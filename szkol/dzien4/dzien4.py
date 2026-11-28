# funkcja pomocnicza, wypisuje w konsoli tytul aktualnego tematu
def linia_separatora(tytul='Pliki tekstowe'):
    print('='*60)
    print(f'{tytul:^60}')
    print('='*60)


# ============================================================
# 14. Moduly
# ============================================================

linia_separatora(tytul='moduly')

# Definiowanie modułów
# Moduly to sa pliki z kodem Pythona, ktore mozemy zaimportowac i uzywac w swoim programie


# Dokumentacje danych modulow
# wejsc na strone dokumentacji:
# https://docs.python.org/3/library/math.html
# https://docs.python.org/3/library/random.html


# Import calej biblioteki
# modul math - funkcje matematyczne
import math

print(math.ceil(3.2))  # 4
print(math.floor(3.8)) # 3

# help()
# help(math.gamma) #--> q to close
print(dir(math))

# lista moze sie troche roznic w zaleznosci od wersji Pythona
# ['__doc__', '__loader__', '__name__', '__package__', '__spec__',
# 'acos', 'acosh', 'asin', 'asinh', 'atan', 'atan2', 'atanh', 'cbrt',
# 'ceil', 'comb', 'copysign', 'cos', 'cosh', 'degrees', 'dist', 'e',
# 'erf', 'erfc', 'exp', 'exp2', 'expm1', 'fabs', 'factorial', 'floor',
# 'fma', 'fmod', 'frexp', 'fsum', 'gamma', 'gcd', 'hypot', 'inf', 'isclose',
# 'isfinite', 'isinf', 'isnan', 'isqrt', 'lcm', 'ldexp', 'lgamma', 'log',
# 'log10', 'log1p', 'log2', 'modf', 'nan', 'nextafter', 'perm', 'pi', 'pow',
# 'prod', 'radians', 'remainder', 'sin', 'sinh', 'sqrt', 'sumprod', 'tan', 'tanh',
# 'tau', 'trunc', 'ulp']

# Import calej biblioteki z aliasem
import math as m

print(m.ceil(3.2))  # 4
print(m.floor(3.8)) # 3

# import calej biblioteki bez uzywania nazwy modulu
from math import *

print(ceil(3.2))  # 4
print(floor(3.8)) # 3


# import funkcji ktorych potrzebujemy z modulu
from math import ceil, floor

print(ceil(3.2))  # 4
print(floor(3.8)) # 3


# Pulapki
# * po imporcie math przypisanie math = 5 nadpisuje modul i math.sqrt przestaje dzialac
# * import wszystkich funkcji z modulu bez prefixu 'from math import *', moze nadpisac nasze zmienne o tej samej nazwie

linia_separatora(tytul='modul random')

# modul random --> odpowiedzialny za losowanie
import random
print(random.randint(1,10))     # losowa liczba miedzy 1-10
print(random.choice(['a','b'])) # losowy elementy z listy
print(random.random())          # losowa liczba od 0.0 do 1.0, ale nigdy rowno 1.0

lista = [1,2,3,4,5]
random.shuffle(lista)
print(lista)

# losowanie wielu elementow
print(random.sample(range(1,50),6)) # 6 losowych liczb bez powtorzen


linia_separatora(tytul='modul datetime')

# modul datetime --> daty i czas
from datetime import datetime, date, timedelta

dzisiaj = date.today()
print(dzisiaj) # 2026-11-26

teraz = datetime.now()
print(teraz)                            # 2026-11-26 13:23:47.548366
print(teraz.strftime("%d.%m.%Y %H:%M")) # 26.11.2026 13:23

print(dzisiaj.weekday()) # 3

# dodawanie/odejmowanie dni od daty
za_tydzien = dzisiaj + timedelta(days=7)
tydzien_temu = dzisiaj - timedelta(days=7)
print(f'Za tydzien: {za_tydzien}')          # Za tydzien: 2026-12-03
print(f'Tydzien_temu: {tydzien_temu}')      # Tydzien_temu: 2026-11-19

# roznica miedzy dwiema datami
swieta = date(2026,12,25)
ile_dni = swieta - dzisiaj
print(f'Dni do swiat: {ile_dni.days}') # Dni do swiat: 29


# pobranie samych skladowych daty
print(dzisiaj.year, dzisiaj.month, dzisiaj.day) # 2026 11 26


# 14.1 - Zaimportuj moduł math. Oblicz i wypisz: pierwiastek z 144,
# wartość liczby pi zaokrągloną do 2 miejsc po przecinku, oraz math.pow(2, 10).

import math
print(math.sqrt(144))
print(round(math.pi, 2))
print(math.pow(2, 10))

# 14.2 - Zaimportuj moduł random.
# Wylosuj 5 liczb z zakresu 1-100 i wypisz je na ekranie (użyj pętli).

import random
liczby = []
for i in range(5):
    liczby.append(str(random.randint(1, 100)))
print(", ".join(liczby))

import random
for i in range(5):
    liczba = random.randint(1, 100)
    if i < 4:
        print(liczba, end=", ")
    else:
        print(liczba)

# 14.3 - Zaimportuj date z modułu datetime. Wypisz
# dzisiejszą datę oraz dzień tygodnia (0 = poniedziałek, 6 = niedziela).

from datetime import date
dzisiaj = date.today()
print(dzisiaj)
print(dzisiaj.weekday())


linia_separatora(tytul='zewnetrzne moduly')

# import requests # ModuleNotFoundError: No module named 'requests'


# Wirtualne srodowisko venv krok po kroku
# Wszystkie polecenia ponizej wpisujemy w wierszu polecen
# (cmd na Windows, terminal na Linux i macOS), nie w Pythonie


# KROK 1. Sprawdzenie wersji Pythona
#     'python --version'
#     'python3 --version'    # --> macOS i czesto Linux
#
#     Wersje zapisujemy w pliku README.txt, zeby w przyszlosci
#     mozna bylo bez problemu odpalic projekt na tej samej wersji


# KROK 2. Przejscie do folderu z projektem (w nim powstanie venv)
#     'cd /home/labuser/Pulpit/sprawdzanie'              # --> linux
#     'cd /Users/nazwa_uzytkownika/Desktop/sprawdzanie'  # --> macOS
#     'cd C:\Users\.....'                                # --> windows


# KROK 3. Utworzenie i aktywacja wirtualnego srodowiska
#     Tworzenie:
#     'python -m venv venv'
#     'python3 -m venv venv'          # --> macOS
#
#     Aktywacja:
#     'source venv/bin/activate'      # --> linux i macOS
#     'venv\Scripts\activate'         # --> windows


# KROK 4. Wyjscie z wirtualnego srodowiska
#     'deactivate'
#
#     Wracamy wtedy do zwyklego Pythona z komputera,
#     a (venv) znika z poczatku linii w wierszu polecen


# KROK 5. Sprawdzenie zainstalowanych bibliotek (w aktywnym venv)
#     'pip list'
#
#     Wynik w swiezym venv, jest tylko pip:
#     Package Version
#     ------- -------
#     pip     25.1.1


# KROK 6. Instalacja bibliotek
#     'pip install requests'
#
#     Wynik 'pip list':
#     Package            Version
#     ------------------ ----------
#     certifi            2026.11.20
#     charset-normalizer 3.5.3
#     idna               3.20
#     pip                25.1.1
#     requests           2.34.2
#     urllib3            2.8.0
#
#     Instalacja konkretnej wersji:
#     'pip install requests==2.27.1'
#
#     Wynik 'pip list':
#     Package            Version
#     ------------------ ----------
#     certifi            2026.11.20
#     charset-normalizer 2.0.12
#     idna               3.20
#     pip                25.1.1
#     requests           2.27.1
#     urllib3            1.26.20
#
#     Inne warianty:
#     'pip install "requests>=2.28.0"'  # --> wersja minimalna, zainstaluje 2.28.0 lub nowsza
#     'pip install --upgrade requests'  # --> aktualizacja requests do najnowszej wersji
#     'pip install --upgrade pip'       # --> aktualizacja samego pip
#     'pip install requests flask'      # --> instalacja kilku bibliotek naraz


# KROK 7. Zapisanie listy bibliotek z dokladnymi wersjami do pliku
#     'pip freeze > requirements.txt'


# KROK 8. Instalacja wszystkich bibliotek z pliku, np. na innym komputerze
#     'pip install -r requirements.txt'


# KROK 9. Odinstalowanie bibliotek
#     'pip uninstall requests'                # --> pip zapyta o potwierdzenie
#     'pip uninstall requests -y'             # --> bez pytania o potwierdzenie
#     'pip uninstall -r requirements.txt'     # --> wszystkie z pliku, z pytaniem
#     'pip uninstall -r requirements.txt -y'  # --> wszystkie z pliku, bez pytania

# Swoj wlasny modul

# import modul

from modul import dodaj,odejmij
import modul

print(dodaj(2,6))
print(modul.__doc__)


# ============================================================
# 15. Korzystanie z plikow tekstowych
# ============================================================

linia_separatora(tytul='pliki tekstowe')

# Python ma dwa sposoby otwierania plikow:

"""
# Niezalecany, musimy pamietac o zamknieciu
plik = open('dane.txt', 'r', encoding='utf-8')
# ... # jesli tu wystapi blad, plik.close() sie nie wykona
# ...
print('')
plik.close()
"""

# Zalecany: with sam zamyka plik po zakonczeniu bloku
# sciezka wzgledna

# obsluga bledu
try:
    with open('dane.txt', 'r', encoding='utf-8') as plik: #FileNotFoundError: [Errno 2] No such file or directory: 'dane.txt'
        pass
except FileNotFoundError:
    print('Plik nie istnieje')


# sciezka bezwzgledna, zadziala o ile tam jest plik
try:
    with open('/home/labuser/Pulpit/szkolenie/dzien4/dane.txt', 'r', encoding='utf-8') as plik:
        pass
except FileNotFoundError:
    print('Nie ma pliku pod tym adresem na tym komputerze')


# Jak sobie najlepiej poradzic ze sciezkami

import os

print(os.getcwd())

# __file__ to sciezka do pliku.py

katalog_skryptu = os.path.dirname(os.path.abspath(__file__))
sciezka_dane = os.path.join(katalog_skryptu,'dane.txt')

print(katalog_skryptu)
print(sciezka_dane)


linia_separatora(tytul='read')

# read() # przeczytanie calego pliku tekstowego
with open(sciezka_dane, 'r', encoding='utf-8') as plik:
    zawartosc = plik.read()
    print(zawartosc)
    zawartosc = plik.read() # wyswietla nic bo kursor przeszedl na koniec
    print(zawartosc)

linia_separatora(tytul='readlines()')

# readlines() # wrzucenie zawartosci liniami jako liste
with open(sciezka_dane, 'r', encoding='utf-8') as plik:
    zawartosc = plik.readlines()
    print(zawartosc) # ['Ala ma kota\n', 'Ola ma psa\n', 'Kasia lubi programować w Pythonie\n',
    # 'Bartek je śniadanie o ósmej\n', 'Zofia czyta książkę wieczorem\n']


linia_separatora(tytul='readline()')

# readline() czytanie pliku linijka po linijce
with open(sciezka_dane, 'r', encoding='utf-8') as plik:
    linijka1 = plik.readline()
    print(linijka1)
    linijka2 = plik.readline()
    linijka3 = plik.readline()
    linijka4 = plik.readline()
    linijka5 = plik.readline()
    linijka6 = plik.readline()
    print(linijka2.strip())
    print(linijka3)
    print(linijka4)
    print(linijka5)
    print(linijka6)  # kursor na koncu pliku, nie ma co wyswietlic

with open(sciezka_dane, 'r', encoding='utf-8') as plik:
    for linia in plik:
        print(linia.strip())


linia_separatora(tytul='seek()')
# seek()
with open(sciezka_dane, 'r', encoding='utf-8') as plik:
    zawartosc = plik.read()
    print(zawartosc)            # czyta pierwszy
    plik.seek(0)                # wraca na poczatek
    zawartosc = plik.read()     # mozna jeszcze raz przeczytac
    print(zawartosc)
    plik.seek(10)               # seek liczy bajty, nie znaki, polska litera zajmuje 2 bajty
    zawartosc = plik.read()     # czyta od 10 bajtu do konca pliku
    print(zawartosc)

linia_separatora(tytul='tell()')

# tell() zwraca aktualna pozycje kursora w pliku (w bajtach)
with open(sciezka_dane, 'r', encoding='utf-8') as plik:
    linijka1 = plik.readline()
    pozycja = plik.tell()
    print(linijka1)

    linijka2 = plik.readline()
    linijka3 = plik.readline()
    print(linijka2.strip())
    print(linijka3)

    plik.seek(pozycja)
    linijka4 = plik.readline()
    print(linijka4)

    linijka5 = plik.readline()
    print(f'Dlugosc linii: {len(linijka5)}')

linia_separatora(tytul='zliczanie linii')

with open(sciezka_dane, 'r', encoding='utf-8') as plik:
    ile_linii = len(plik.readlines())
    print(f'Plik ma {ile_linii} linii')


# 15.1 - Pobierz/utwórz plik osoby.txt z następującą zawartością (5 linii, jedna osoba na linię):

# Anna Kowalska
# Jan Nowak
# Maria Wiśniewska
# Piotr Zieliński
# Katarzyna Lewandowska

# Mając ten plik, napisz program, który po kolei (jedno pod drugim, żeby zobaczyć różnicę między metodami):

#     wczyta cały plik jako jeden string (read()) i go wypisze,
#     wczyta plik jako listę linii (readlines()) i wypisze tę listę (zwróć uwagę na \n na końcu każdej linii),
#     przeiteruje po pliku pętlą for i wypisze każdą osobę bez \n (użyj .strip()),
#     wczyta tylko pierwsze dwie linie przez dwukrotne wywołanie readline(),
#     użyje seek(0), żeby wrócić na początek pliku, a następnie policzy i wypisze, ile linii ma plik (przez len(readlines())).

# Każdy z tych 5 kroków rób w osobnym bloku with open(...) (tak jak w przykładach powyżej) -- dzięki temu zobaczysz, że każde kolejne otwarcie pliku zaczyna czytanie od nowa, od początku.

sciezka_osoby = os.path.join(katalog_skryptu,'osoby.txt')

# read()
with open(sciezka_osoby, 'r', encoding='utf-8') as plik:
    print(plik.read())

# readlines()
with open(sciezka_osoby, 'r', encoding='utf-8') as plik:
    print(plik.readlines())

# petla for i strip()
with open(sciezka_osoby, 'r', encoding='utf-8') as plik:
    for linia in plik:
        print(linia.strip())

# dwa razy readline()
with open(sciezka_osoby, 'r', encoding='utf-8') as plik:
    print(plik.readline().strip())
    print(plik.readline().strip())

# seek(0) i liczenie linii
with open(sciezka_osoby, 'r', encoding='utf-8') as plik:
    plik.seek(0)
    print(f'Plik ma {len(plik.readlines())} linii')


# Zapis w plikach tekstowych
# Tryby otwarcia pliku --> 'w' 'a'

linia_separatora(tytul='Zapis w plikach tekstowych')

sciezka_wynik = os.path.join(katalog_skryptu,'wynik.txt')
sciezka_imiona = os.path.join(katalog_skryptu,'imiona.txt')
sciezka_liczby = os.path.join(katalog_skryptu,'liczby.txt')
sciezka_suma = os.path.join(katalog_skryptu,'suma.txt')


linia_separatora(tytul='Tryb w')
# 'w' tryb zapisu
# nadpisuje plik (kasuje poprzednia zawartosc )
with open(sciezka_wynik, 'w', encoding='utf-8') as plik:
    plik.write('Pierwsza linijka\n')
    plik.write('Druga linijka\n')

linia_separatora(tytul='Tryb a')
# 'a' tryb zapisu
# dopisuje na koncu pliku
with open(sciezka_wynik, 'a', encoding='utf-8') as plik:
    plik.write('Trzecia linijka(dopisana)\n')

linia_separatora(tytul='Przyklady')

imiona = ['Anna','Jan','Kasia']
with open(sciezka_imiona, 'w', encoding='utf-8') as plik:
    for imie in imiona:
        plik.write(imie + '\n')

with open(sciezka_liczby, 'r', encoding='utf-8') as plik:
    liczby = [int(linia.strip()) for linia in plik]

print(liczby)

suma = sum(liczby)

with open(sciezka_suma, 'w', encoding='utf-8') as plik:
    plik.write(f'Suma liczb: {suma}\n')
    plik.write(f"Srednia: {suma / len(liczby):.2f}\n")


# 15.2 - Utwórz plik notatka.txt i zapisz do niego 3 dowolne zdania (każde w osobnej linii).

sciezka_notatka = os.path.join(katalog_skryptu,'notatka.txt')

with open(sciezka_notatka, 'w', encoding='utf-8') as plik:
    plik.write('Python jest super.\n')
    plik.write('Lubie programowac.\n')
    plik.write('Dzisiaj uczymy sie plikow.\n')

# 15.3 - Odczytaj plik notatka.txt i wypisz każdą linię z numerem (np. 1: Python jest super.).

with open(sciezka_notatka, 'r', encoding='utf-8') as plik:
    for numer, linia in enumerate(plik, start=1):
        print(f'{numer}: {linia.strip()}')

# 15.4 - Dopisz do pliku notatka.txt jeszcze jedno zdanie (tryb "a"). Następnie odczytaj cały plik i wypisz go.

with open(sciezka_notatka, 'a', encoding='utf-8') as plik:
    plik.write('To zdanie zostalo dopisane.\n')

with open(sciezka_notatka, 'r', encoding='utf-8') as plik:
    print(plik.read())


# ============================================================
# 16. Dane zdalne, wykorzystanie uslug sieciowych
# ============================================================

linia_separatora(tytul='Dane zdalne')

# API (Application Programming Interface)--> sposob komunikacji miedzy programami. Najczesciej pobieramy z nich dane
# w formacie json [{},{},{},{}]

# Pobieranie danych za pomocą GET
# Przesyłanie danych za pomocą POST

# testowe api --> https://jsonplaceholder.typicode.com/todos/

import requests

# pobieramy dane z darmowego API testowego
odpowiedz = requests.get('https://jsonplaceholder.typicode.com/todos/2')

# sprawdzamy status
print(odpowiedz.status_code) # 200

# 2xx --> prawidlowe dzialanie
# 4xx --> blad po stronie klienta, np. 404 nie ma takiej strony, 401 brak autoryzacji
# 5xx --> blad po stronie serwera

dane = odpowiedz.json()
print(dane) # {'userId': 1, 'id': 2, 'title': 'quis ut nam facilis et officia qui', 'completed': False}

print(dane['title']) # quis ut nam facilis et officia qui


odpowiedz = requests.get('https://jsonplaceholder.typicode.com/users')
uzytkownicy = odpowiedz.json()

# wypisanie imion i nicku

for u in uzytkownicy[:3]: # pierwsze 3 --> 0 1 2
    # Uwaga: w Pythonie starszym niz 3.12 te same apostrofy wewnatrz f-stringa daja SyntaxError i nie uruchomi sie caly plik
    print(f'{u['name']}--{u['username']}')

# Leanne Graham--Bret
# Ervin Howell--Antonette
# Clementine Bauch--Samantha

# 16.1 - Pobierz dane posta o id=5 z https://jsonplaceholder.typicode.com/posts/5.
# Wypisz tytuł i treść posta.

odpowiedz = requests.get('https://jsonplaceholder.typicode.com/posts/5')
post = odpowiedz.json()

print(post['title']) # nesciunt quas odio
print(post['body'])


# Parametry --> get

params = {"userId": 1}
odpowiedz = requests.get('https://jsonplaceholder.typicode.com/posts',params=params)

posty = odpowiedz.json()

print(f'Liczba postow uzytkownika 1: {len(posty)}') # Liczba postow uzytkownika 1: 10


# Obsluga bledow

try:
    odpowiedz = requests.get('https://jsonplaceholder.typicode.com/posts99999',timeout=5)
    if odpowiedz.status_code == 200:
        dane = odpowiedz.json()
        print(dane)
    elif odpowiedz.status_code == 404:
        print('Nie znaleziono zasobu!')
    else:
        print(f'Blad: {odpowiedz.status_code}')
except requests.exceptions.ConnectionError:
    print('Brak polaczenia z internetem!')
except requests.exceptions.Timeout:
    print('Przekroczono czas oczekiwania!')


# Post -- wysylanie danych

nowy_post = {
    "userId": 1,
    "id": 99,
    "title": "Moj post",
    "body": "tresc posta"
}

odpowiedz = requests.post('https://jsonplaceholder.typicode.com/posts',json=nowy_post)

# id nadaje serwer, dlatego zamiast 99 wraca 101
# jsonplaceholder tylko udaje zapis, posta 101 nie da sie potem pobrac
print(odpowiedz.status_code)  # 201
print(odpowiedz.json())       # {'userId': 1, 'id': 101, 'title': 'Moj post', 'body': 'tresc posta'}


# Bonus (headers)

headers = {
    "Authorization": 'Bearer Twoj_token',
    'Content-Type': 'application/json'
}

# to tylko przyklad, api.example.com nie istnieje, wiec zawsze wypisze 'jakis blad'
try:
    odpowiedz = requests.get('https://api.example.com/posts',headers=headers)
except:
    print('jakis blad')


# Api do testowania darmowe

# jsonplaceholder.typicode.com
# pokeapi.co/api/v2/pokemon/pikachu
# open-meteo.com/en/docs
# dog.ceo/api/breeds/image/random


# ============================================================
# 18. Wstep do obiektowosci
# ============================================================

linia_separatora(tytul='Obiektowosc')

# klasa to szablon (przepis), ktory opisuje jakie dane i zachowania ma jakis konkretny obiekt.
# Obiekt to konkretna instancja utworzona z klasy

# prosta klasa - Osoba
class Osoba:
    pass

anna = Osoba()
jan = Osoba()

anna.imie = 'Ania' # atrybut
jan.imie = 'Jan'   # atrybut

print(anna.imie) # Ania
print(jan.imie)  # Jan


class Zwierze:
    gatunek = 'piesowaty' # atrybut klasy, wspolny dla wszystkich obiektow

burek = Zwierze()
reksiu = Zwierze()

print(burek.gatunek)   # piesowaty
print(reksiu.gatunek)  # piesowaty
reksiu.gatunek = 'wilkowaty'
print(burek.gatunek)   # piesowaty
print(reksiu.gatunek)  # wilkowaty

zoja = Zwierze()
print(zoja.gatunek) # piesowaty


class Osoba:
    # konstruktor --> uruchamiany automatycznie przy tworzeniu obiektu
    def __init__(self,imie,wiek):
        self.imie = imie
        self.wiek = wiek

# anna = Osoba() # TypeError: Osoba.__init__() missing 2 required positional arguments: 'imie' and 'wiek'
anna = Osoba('Anna',34)
jan = Osoba('Jan',23)

print(anna.imie,anna.wiek) # Anna 34
print(jan.imie,jan.wiek)   # Jan 23

anna.imie = 'Alicja'
print(anna.imie) # Alicja
# print(anna.gatunek) # AttributeError: 'Osoba' object has no attribute 'gatunek'
anna.gatunek = 'homo sapiens'
print(anna.gatunek) # homo sapiens


class Zwierze:
    def __init__(self,imie,rasa,wiek=1):
        self.imie = imie
        self.rasa = rasa
        self.wiek = wiek

burek = Zwierze('Burek','wilk')
reksiu = Zwierze('Reksiu','spanielowaty',wiek=5)

print(burek.imie,burek.rasa,burek.wiek)    # Burek wilk 1
print(reksiu.imie,reksiu.rasa,reksiu.wiek) # Reksiu spanielowaty 5

# 18.1 - Stwórz klasę Produkt z atrybutami nazwa, cena i ilosc. Utwórz listę trzech produktów
# (np. mleko, chleb, masło). W pętli wypisz każdy produkt w formacie Mleko: 3 szt. x 4.5 zł = 13.5 zł,
# a na końcu łączną wartość wszystkich produktów: Razem: ... zł.

class Produkt:
    def __init__(self, nazwa, cena, ilosc):
        self.nazwa = nazwa
        self.cena = cena
        self.ilosc = ilosc

produkty = [
    Produkt('Mleko', 4.5, 3),
    Produkt('Chleb', 6.0, 2),
    Produkt('Maslo', 8.0, 1)
]

razem = 0
for p in produkty:
    wartosc = p.cena * p.ilosc
    razem += wartosc
    print(f'{p.nazwa}: {p.ilosc} szt. x {p.cena} zl = {wartosc} zl')

print(f'Razem: {razem} zl')

# Mleko: 3 szt. x 4.5 zl = 13.5 zl
# Chleb: 2 szt. x 6.0 zl = 12.0 zl
# Maslo: 1 szt. x 8.0 zl = 8.0 zl
# Razem: 33.5 zl

# 18.2 - Stwórz klasę Ksiazka z atrybutami tytul, autor i rok_wydania. Utwórz 3 obiekty (dowolne książki)
# i wyświetl dla każdej zdanie w stylu "Zbrodnia i kara" (Dostojewski, 1866).

class Ksiazka:
    def __init__(self, tytul, autor, rok_wydania):
        self.tytul = tytul
        self.autor = autor
        self.rok_wydania = rok_wydania

ksiazki = [
    Ksiazka('Zbrodnia i kara', 'Dostojewski', 1866),
    Ksiazka('Lalka', 'Prus', 1890),
    Ksiazka('Pan Tadeusz', 'Mickiewicz', 1834)
]

for k in ksiazki:
    print(f'"{k.tytul}" ({k.autor}, {k.rok_wydania})')

# "Zbrodnia i kara" (Dostojewski, 1866)
# "Lalka" (Prus, 1890)
# "Pan Tadeusz" (Mickiewicz, 1834)


# Metody

# metody to takie funkcje zdefiniowane wewnatrz klasy. Zawsze przyjmuje self jako pierwszy parametr

class KontoBankowe:
    def __init__(self,wlasciciel,saldo=0):
        self.wlasciciel = wlasciciel
        self.saldo = saldo

    def wplata(self,kwota):
        self.saldo += kwota
        print(f'Wplacono {kwota} zl. Saldo: {self.saldo} zl')

    def wyplata(self, kwota):
        if kwota > self.saldo:
            print('Brak wystarczajacych srodkow!')
        else:
            self.saldo -= kwota
            print(f'Wyplacono {kwota} zl. Saldo: {self.saldo} zl')

    def stan(self):
        print(f'Konto {self.wlasciciel}: {self.saldo} zl')

konto = KontoBankowe('Anna',1000)

konto.wplata(500)    # Wplacono 500 zl. Saldo: 1500 zl
konto.wyplata(200)   # Wyplacono 200 zl. Saldo: 1300 zl
konto.wyplata(4000)  # Brak wystarczajacych srodkow!
konto.stan()         # Konto Anna: 1300 zl

# wyplata(400) # NameError: name 'wyplata' is not defined
# Metoda wyplata nalezy do klasy KontoBankowe, wywolujemy ja przez obiekt, np. konto.wyplata(400)


# Samochod

class Samochod:
    def __init__(self,marka,predkosc=0):
        self.marka = marka
        self.predkosc = predkosc

    def przyspiesz(self,ile):
        self.predkosc += ile
        print(f'{self.marka} jedzie {self.predkosc} km/h')

    def hamuj(self,ile):
        self.predkosc = max(0, self.predkosc - ile)
        print(f"{self.marka} jedzie {self.predkosc} km/h")

auto = Samochod('Toyota')
auto.przyspiesz(50) # Toyota jedzie 50 km/h
auto.przyspiesz(30) # Toyota jedzie 80 km/h
auto.hamuj(20)      # Toyota jedzie 60 km/h
auto.hamuj(500)     # Toyota jedzie 0 km/h

# 18.3 - Stwórz klasę Pies z atrybutem imie. Dodaj metodę szczekaj(), która wypisuje "{imie} szczeka: Hau hau!".

class Pies:
    def __init__(self, imie):
        self.imie = imie

    def szczekaj(self):
        print(f'{self.imie} szczeka: Hau hau!')

burek = Pies('Burek')
burek.szczekaj() # Burek szczeka: Hau hau!

# 18.4 - Stwórz klasę Pracownik z atrybutami imie i pensja. Dodaj metodę podwyzka(procent),
# która zwiększa pensję o podany procent i wypisuje nową pensję (np. "Nowa pensja: 5500.0 zł").

class Pracownik:
    def __init__(self, imie, pensja):
        self.imie = imie
        self.pensja = pensja

    def podwyzka(self, procent):
        self.pensja = self.pensja + self.pensja * procent / 100
        print(f'Nowa pensja: {self.pensja} zl')

anna = Pracownik('Anna', 5000)
anna.podwyzka(10) # Nowa pensja: 5500.0 zl

# 18.5 - Rozszerz klasę Samochod o atrybut paliwo (domyślnie 0) oraz metody tankuj(litry)
# (dolewa paliwo do zbiornika) i stan_paliwa() (wypisuje aktualny poziom paliwa).

class Samochod:
    def __init__(self, marka, predkosc=0, paliwo=0):
        self.marka = marka
        self.predkosc = predkosc
        self.paliwo = paliwo

    def przyspiesz(self, ile):
        self.predkosc += ile
        print(f'{self.marka} jedzie {self.predkosc} km/h')

    def hamuj(self, ile):
        self.predkosc = max(0, self.predkosc - ile)
        print(f'{self.marka} jedzie {self.predkosc} km/h')

    def tankuj(self, litry):
        self.paliwo += litry

    def stan_paliwa(self):
        print(f'{self.marka} ma {self.paliwo} l paliwa')

auto = Samochod('Toyota')
auto.stan_paliwa()  # Toyota ma 0 l paliwa
auto.tankuj(40)
auto.stan_paliwa()  # Toyota ma 40 l paliwa


# Metody magiczne __str__ (dunders methods)
# proba printowania instancji klasy Osoba
class Osoba:
    def __init__(self,imie,wiek):
        self.imie = imie
        self.wiek = wiek

# Bez __str__
anna = Osoba('Anna',25)
print(anna) # <__main__.Osoba object at 0x79fdefef0980>

class Osoba:
    def __init__(self,imie,wiek):
        self.imie = imie
        self.wiek = wiek

    def __str__(self):
        return f'Osoba: {self.imie}, wiek: {self.wiek}'

# Z __str__
anna = Osoba('Anna',25)
print(anna) # Osoba: Anna, wiek: 25


class DruzynaProsta:
    def __init__(self,nazwa,zawodnicy):
        self.nazwa = nazwa
        self.zawodnicy = zawodnicy

d1 = DruzynaProsta("Orly",['Adam','Ola'])
d2 = DruzynaProsta('Lwy',['Jan','Zdzisiek','Staszek'])

# print(d1 < d2) # TypeError: '<' not supported between instances of 'DruzynaProsta' and 'DruzynaProsta'

# print(d1 + d2)  # TypeError: unsupported operand type(s) for +: 'DruzynaProsta' and 'DruzynaProsta'


class DruzynaProsta:
    def __init__(self,nazwa,zawodnicy):
        self.nazwa = nazwa
        self.zawodnicy = zawodnicy

    def __contains__(self,osoba):  # contains - metoda magiczna, sprawdza czy element znajduje sie w druzynie
        return osoba in self.zawodnicy

    def __lt__(self, other): # lt porownanie <
        return len(self.zawodnicy) < len(other.zawodnicy)

    def __gt__(self, other): # gt porownanie >
        return len(self.zawodnicy) > len(other.zawodnicy)

    def __add__(self, other): # add dodawanie +
        return DruzynaProsta(f'{self.nazwa} + {other.nazwa}', self.zawodnicy + other.zawodnicy)

d = DruzynaProsta("Orly",['Adam','Ola'])
lwy = DruzynaProsta('Lwy',['Jan','Zdzisiek','Staszek'])


# __contains__ w akcji
print('Ola' in d)           # True
print('Janoszek' in lwy)    # False

# __lt__ __gt__ w akcji
print(d > lwy) # False
print(d < lwy) # True


# __add__ w akcji --> '+' laczy dwie druzyny w nowa
polaczona = d + lwy
print(polaczona.nazwa)     # Orly + Lwy
print(polaczona.zawodnicy) # ['Adam', 'Ola', 'Jan', 'Zdzisiek', 'Staszek']


# Nie pokazane metody magiczne
# __len__    --> len()
# __eq__     --> ==


# 18.6 - Stwórz klasę Prostokat z atrybutami a i b.
# Dodaj metody pole() i obwod(), które zwracają wynik. Dodaj __str__.

class Prostokat:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def pole(self):
        return self.a * self.b

    def obwod(self):
        return 2 * self.a + 2 * self.b

    def __str__(self):
        return f'Prostokat {self.a} x {self.b}'

p = Prostokat(3, 5)
print(p)          # Prostokat 3 x 5
print(p.pole())   # 15
print(p.obwod())  # 16


# klasa z walidacja danych

class Uczen:
    def __init__(self, imie, ocena):
        self.imie = imie
        if ocena < 1 or ocena > 6:
            raise ValueError(f'Ocena musi byc 1-6, nie {ocena}')
        self.ocena = ocena

# Uczen('adam',8) # ValueError: Ocena musi byc 1-6, nie 8

class Gracz:
    liczba_graczy = 0 # atrybut klasy, licznik wspolny dla wszystkich graczy

    def __init__(self,nick):
        self.nick = nick
        Gracz.liczba_graczy += 1

g1 = Gracz('Ola')
g2 = Gracz('Adam')
print(Gracz.liczba_graczy) # 2


# ============================================================
# Dodatek. Sprawdzanie czasu realizacji kodu
# porownanie czasu dwoch rozwiazan zadania 14.2
# ============================================================

linia_separatora(tytul='Sprawdzanie czasu realizacji kodu')

import random
import time

ile = 10000 # ile liczb losujemy, im wiecej tym lepiej widac roznice

# sposob 1 - zbieramy liczby do listy i na koncu jeden print
start = time.time()
liczby = []
for i in range(ile):
    liczby.append(str(random.randint(1, 100)))
print(", ".join(liczby))
czas1 = time.time() - start

# sposob 2 - print przy kazdej liczbie
start = time.time()
for i in range(ile):
    liczba = random.randint(1, 100)
    if i < ile - 1:
        print(liczba, end=", ")
    else:
        print(liczba)
czas2 = time.time() - start

print('*'*50)

print(f'Sposob 1 (lista + join, jeden print): {czas1:.4f} s')
print(f'Sposob 2 (print przy kazdej liczbie): {czas2:.4f} s')
