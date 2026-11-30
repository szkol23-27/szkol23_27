# konwerter --> bierze csv z folderu dane_konwerter, robi z nich jeden nowy plik i kasuje stare
# dane jak w eksporcie sklepu (16 kolumn)
# przyklady leza w folderze przyklady i nigdy nie sa kasowane --> kopiujesz je recznie do dane_konwerter
# jak dane_konwerter jest pusty --> wypisuje brak plikow
import os
import csv


# krok 1 - sciezki
# __file__ to ten plik .py, dirname obcina nazwe pliku --> zostaje folder ze skryptem
# os.path.join skleja folder z nazwa, sam dobiera \ albo / pod system
folder = os.path.dirname(os.path.abspath(__file__))
folder_dane = os.path.join(folder, "dane_konwerter")   # stad bierzemy i stad kasujemy
folder_wynik = os.path.join(folder, "wynik")
plik_wynik = os.path.join(folder_wynik, "wszystkie_zamowienia.csv")

os.makedirs(folder_dane, exist_ok=True)    # exist_ok=True --> nie ma bledu jak folder juz jest
os.makedirs(folder_wynik, exist_ok=True)


# krok 2 - sprawdzamy czy w dane_konwerter sa jakies csv
# jak nie ma --> komunikat i koniec, nic nie zapisujemy
csv_w_danych = [n for n in os.listdir(folder_dane) if n.endswith(".csv")]
if len(csv_w_danych) == 0:
    print("brak plikow csv w", folder_dane)
    print("wrzuc tam pliki, np skopiuj z folderu przyklady")
    exit()


# krok 3 - jakie kolumny bierzemy
# eksport ma 16 kolumn (imie, email, telefon, adres...), nam wystarczy kilka
potrzebne = ["id_zamowienia", "data", "miasto", "produkt", "ilosc", "cena_netto"]


# krok 4 - lista plikow w folderze
# os.listdir zwraca same nazwy, np ['eksport_grudzien.csv', 'eksport_listopad.csv']
pliki = os.listdir(folder_dane)
print("w folderze sa:", pliki)


# krok 5 - czytamy kazdy csv po kolei i zbieramy wiersze do jednej listy
wszystkie = []
przeczytane = []   # zapamietujemy co przeczytalismy, to potem skasujemy

for nazwa in pliki:
    if not nazwa.endswith(".csv"):
        continue   # inne pliki (txt itd) pomijamy

    sciezka = os.path.join(folder_dane, nazwa)   # pelna sciezka do pliku, sama nazwa nie wystarczy

    with open(sciezka, "r", newline="", encoding="utf-8") as plik:
        czytnik = csv.DictReader(plik, delimiter=";")   # naglowek --> klucze slownika
        ile = 0
        for wiersz in czytnik:
            # z calego wiersza bierzemy tylko potrzebne kolumny
            nowy = {}
            for kolumna in potrzebne:
                nowy[kolumna] = wiersz[kolumna]
            nowy["plik"] = nazwa   # dopisujemy skad wiersz przyszedl
            wszystkie.append(nowy)
            ile += 1

    przeczytane.append(sciezka)
    print(nazwa, "-->", ile, "wierszy")


# krok 6 - zapis jednego nowego pliku
# tryb w --> za kazdym razem plik robi sie od nowa
with open(plik_wynik, "w", newline="", encoding="utf-8") as plik:
    pisarz = csv.DictWriter(plik, fieldnames=potrzebne + ["plik"], delimiter=";")
    pisarz.writeheader()
    pisarz.writerows(wszystkie)

print("razem", len(wszystkie), "wierszy")
print("zapisano:", plik_wynik)


# krok 7 - kasujemy stare pliki z dane_konwerter (przyklady zostaja)
# dopiero po zapisie, jak cos wyzej sie wywali to stare pliki zostaja
for sciezka in przeczytane:
    os.remove(sciezka)
    print("usunieto", os.path.basename(sciezka))
