"""modul kalkulator - proste dzialania matematyczne"""


def dodaj(a,b):
    return a + b

def odejmij(a,b):
    return a - b


# Pulapka, ze importujac modul wykonujemy caly kod od gory do dolu
# print(odejmij(5,9)) # bez if wypisaloby -4 takze przy imporcie w dzien4.py

# kod w tym if wykona sie tylko przy uruchomieniu modul.py, a nie przy imporcie
if __name__ == "__main__":
    print(odejmij(5,9)) # -4
