import csv
import os
from datetime import datetime

# pliki csv --> to samo co txt, tylko przez modul csv
# w - zapis / nadpisanie, a - dopisanie, r - odczyt, x - tylko nowy plik
# newline="" zawsze przy csv, bez tego na windowsie puste linie miedzy wierszami

# sciezki --> wszystko laduje w folderze csv_pliki obok skryptu
folder = os.path.dirname(os.path.abspath(__file__))
folder_csv = os.path.join(folder, "csv_pliki")
os.makedirs(folder_csv, exist_ok=True)   # tworzy folder jak go nie ma

plik_osoby = os.path.join(folder_csv, "osoby.csv")
plik_log = os.path.join(folder_csv, "log.csv")
plik_tylko_raz = os.path.join(folder_csv, "tylko_raz.csv")
plik_produkty = os.path.join(folder_csv, "produkty.csv")
plik_drogie = os.path.join(folder_csv, "drogie.csv")
plik_uwagi = os.path.join(folder_csv, "uwagi.csv")

print("pliki zapisuja sie w:", folder_csv)


# zapis - tryb w
with open(plik_osoby, "w", newline="", encoding="utf-8") as plik:
    pisarz = csv.writer(plik, delimiter=";")
    pisarz.writerow(["imie", "wiek", "miasto"])   # naglowek
    pisarz.writerow(["Anna", 25, "Warszawa"])
    pisarz.writerows([["Jan", 30, "Krakow"], ["Kasia", 22, "Gdansk"]])   # kilka wierszy naraz

with open(plik_osoby, "r", encoding="utf-8") as plik:
    print(plik.read())


# odczyt - tryb r
# kazdy wiersz to lista stringow, wiek trzeba zamienic na int
with open(plik_osoby, "r", newline="", encoding="utf-8") as plik:
    czytnik = csv.reader(plik, delimiter=";")
    naglowek = next(czytnik)   # pierwszy wiersz osobno
    print(naglowek)
    for imie, wiek, miasto in czytnik:
        print(f"{imie} ma {int(wiek)} lat, {miasto}")

# wszystko naraz do listy
with open(plik_osoby, "r", newline="", encoding="utf-8") as plik:
    print(list(csv.reader(plik, delimiter=";")))


# nadpisanie - znowu w
# stare dane znikaja od razu przy otwarciu pliku
with open(plik_osoby, "w", newline="", encoding="utf-8") as plik:
    pisarz = csv.writer(plik, delimiter=";")
    pisarz.writerow(["imie", "wiek", "miasto"])
    pisarz.writerow(["Piotr", 41, "Poznan"])

with open(plik_osoby, "r", encoding="utf-8") as plik:
    print(plik.read())   # zostal tylko Piotr


# dopisanie - tryb a (append)
# dokleja na koniec, naglowka juz nie dajemy drugi raz
with open(plik_osoby, "a", newline="", encoding="utf-8") as plik:
    pisarz = csv.writer(plik, delimiter=";")
    pisarz.writerow(["Ola", 28, "Wroclaw"])
    pisarz.writerow(["Marek", 35, "Lodz"])

with open(plik_osoby, "r", encoding="utf-8") as plik:
    print(plik.read())   # Piotr + Ola + Marek


# dopisanie z naglowkiem tylko za pierwszym razem --> np. log
# odpal kilka razy, wierszy przybywa
czy_nowy = not os.path.exists(plik_log)
with open(plik_log, "a", newline="", encoding="utf-8") as plik:
    pisarz = csv.writer(plik, delimiter=";")
    if czy_nowy:
        pisarz.writerow(["kiedy", "co"])
    pisarz.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "start"])

with open(plik_log, "r", encoding="utf-8") as plik:
    print(plik.read())


# tryb x --> tworzy plik tylko jak go nie ma, za drugim razem blad
try:
    with open(plik_tylko_raz, "x", newline="", encoding="utf-8") as plik:
        csv.writer(plik, delimiter=";").writerow(["pierwszy", "raz"])
    print("utworzono tylko_raz.csv")
except FileExistsError:
    print("tylko_raz.csv juz jest, nic nie zapisalo")


# DictWriter --> zapis ze slownikow
produkty = [
    {"nazwa": "Laptop", "cena": 3200, "ilosc": 2},
    {"nazwa": "Mysz", "cena": 60, "ilosc": 15},
    {"nazwa": "Monitor", "cena": 900, "ilosc": 4},
]
with open(plik_produkty, "w", newline="", encoding="utf-8") as plik:
    pisarz = csv.DictWriter(plik, fieldnames=["nazwa", "cena", "ilosc"], delimiter=";")
    pisarz.writeheader()
    pisarz.writerows(produkty)

# dopisanie slownika, writeheader juz nie
with open(plik_produkty, "a", newline="", encoding="utf-8") as plik:
    pisarz = csv.DictWriter(plik, fieldnames=["nazwa", "cena", "ilosc"], delimiter=";")
    pisarz.writerow({"nazwa": "Klawiatura", "cena": 250, "ilosc": 7})


# DictReader --> naglowek robi sie kluczami, bierzemy kolumny po nazwie
razem = 0
with open(plik_produkty, "r", newline="", encoding="utf-8") as plik:
    for wiersz in csv.DictReader(plik, delimiter=";"):
        wartosc = float(wiersz["cena"]) * int(wiersz["ilosc"])
        razem += wartosc
        print(wiersz["nazwa"], wartosc)
print("razem:", razem)


# czytamy jeden csv i zapisujemy drugi --> tylko drogie i bez kolumny ilosc
with open(plik_produkty, "r", newline="", encoding="utf-8") as we:
    with open(plik_drogie, "w", newline="", encoding="utf-8") as wy:
        czytnik = csv.DictReader(we, delimiter=";")
        pisarz = csv.DictWriter(wy, fieldnames=["nazwa", "cena"], delimiter=";", extrasaction="ignore")
        pisarz.writeheader()
        for wiersz in czytnik:
            if float(wiersz["cena"]) >= 500:
                pisarz.writerow(wiersz)   # extrasaction="ignore" --> ilosc wylatuje sama

with open(plik_drogie, "r", encoding="utf-8") as plik:
    print(plik.read())


# srednik albo cudzyslow w tekscie --> csv sam daje pole w cudzyslow
with open(plik_uwagi, "w", newline="", encoding="utf-8") as plik:
    pisarz = csv.writer(plik, delimiter=";")
    pisarz.writerow(["id", "uwaga"])
    pisarz.writerow([1, "dzwonic przed; po 16"])
    pisarz.writerow([2, 'klient mowi "pilne"'])

with open(plik_uwagi, "r", encoding="utf-8") as plik:
    print(plik.read())   # w pliku widac cudzyslowy
with open(plik_uwagi, "r", newline="", encoding="utf-8") as plik:
    print(list(csv.reader(plik, delimiter=";")))   # po odczycie normalny tekst
