-- UWAGA: uruchamiaj po jednym zapytaniu (Ctrl+Enter), nie caly skrypt naraz,
-- bo na koncu jest truncate i drop, ktore kasuja tabele pracownicy

-- Tworzenie tabeli
-- ctrl + '-' --zmniejszenie okna scriptu
-- ctrl + '=' --zwiekszenie okna scriptu

-- tabela pracowników
CREATE TABLE if not exists pracownicy (         -- CREATE TABLE(stworzenie tabeli) if not exists(jak tabela juz istnieje, nic nie robi zamiast dawac blad) nazwa_tabeli
    id SERIAL PRIMARY KEY,                      -- id primary key -- unikalna i niepusta wartosc, SERIAL sam nadaje kolejne numery 1, 2, 3...
    imie VARCHAR(50) NOT NULL,                  -- imie (str) 50 zn -- NOT NULL -- nie dopuszcza stworzenia rekordu bez podania wartosci
    nazwisko VARCHAR(50) NOT NULL,              -- nazwisko (str) 50 -- NOT NULL
    email VARCHAR(100) UNIQUE,                  -- email -- unique -- unikalna wartosc inaczej wywala
    wiek INTEGER,                               -- wiek - (int) integer liczba calkowita
    stanowisko VARCHAR(100),                    -- stanowisko (str) do 100 znakow
    pensja DECIMAL(10, 2),                      -- pensja liczba dziesietna, 10 cyfr, w tym 2 po przecinku, dokladna (nie float)
    data_zatrudnienia DATE DEFAULT CURRENT_DATE -- format daty -- default current date (dzisiejsza data)
);

-- przykładowe dane, żeby tabela nie była pusta
INSERT INTO pracownicy (imie, nazwisko, email, wiek, stanowisko, pensja) VALUES
    ('Marek', 'Nowicki', 'marek@gmail.com', 34, 'Programista', 9200),
    ('Anna', 'Mazur', 'anna@mail.com', 29, 'Tester', 6200),
    ('Jan', 'Kowalczyk', 'jan@gmail.com', 41, 'Kierownik', 13000),
    ('Monika', 'Krawczyk', 'monika@mail.com', 23, 'Programista', 7800);


-- Sprawdzic czy tabela jest dodana
select * from pracownicy; -- zwraca cala tabele

-- jeden pracownik za pomoca sql
select * from pracownicy where id = 1;

-- wybrac tylko 3 wiersze
select * from pracownicy limit 3;

-- warunki z konkretnymi kolumnami
select imie,nazwisko, pensja from pracownicy where stanowisko = 'Programista';

--blad
--select imie_kordian,nazwisko, pensja from pracownicy where stanowisko = 'Programista'; --
--SQL Error [42703]: BŁĄD: kolumna "imie_kordian" nie istnieje

-- wiele warunkow z AND
select * from pracownicy where wiek > 25 and pensja > 5000;

-- LIKE, szukanie bez znajomosci calej wartosci
select imie,email from pracownicy where email like '%@gmail.com';

select imie,email from pracownicy where email like '%@gmail'; -- nic nie znajdzie, bo brakuje koncowki .com

select imie,email from pracownicy where email like '%@gmail%';

-- order by
select imie, pensja from pracownicy order by pensja;
select imie, pensja from pracownicy order by pensja DESC;
select imie, pensja from pracownicy order by pensja desc limit 2;

-- Wstawienia danych
INSERT INTO pracownicy (imie, nazwisko, email, wiek, stanowisko, pensja)
VALUES ('Adam', 'Kowalski', 'adam@mail.com', 30, 'Programista', 8500);
select * from pracownicy;


-- zwracanie dodanych wartosci od razu po dodaniu
INSERT INTO pracownicy (imie, nazwisko, email, wiek, stanowisko, pensja)
VALUES ('Ola', 'Nowak', 'ola@mail.com', 28, 'Tester', 6500)
RETURNING id, imie, nazwisko;

-- insert wielu naraz -- dodanie wielu wierszy w jednym momencie
INSERT INTO pracownicy (imie, nazwisko, email, wiek, stanowisko, pensja) VALUES
    ('Kasia', 'Wiśniewska', 'kasia@mail.com', 25, 'Designer', 7000),
    ('Bartek', 'Zieliński', 'bartek@mail.com', 35, 'DevOps', 11000),
    ('Zofia', 'Dąbrowska', 'zofia@mail.com', 27, 'Analityk', 7500);
select * from pracownicy;

-- UPDATE -- zmiana danych
-- ZAWSZE MUSI BYC WARUNEK KOMU ZMIENIAMY DANE
update pracownicy set pensja = 9500 where id = 1;
select * from pracownicy;

update pracownicy set pensja = 6000 where stanowisko = 'Programista';
select * from pracownicy;

-- DELETE -- usuwanie danych
-- ZAWSZE MUSI BYC WARUNEK -- INACZEJ USUNIE NAM CALA TABELE
delete from pracownicy where id = 10;
select * from pracownicy;


delete from pracownicy where wiek > 29;
select * from pracownicy;


-- DDL (DATA DEFINITION LANGUAGE) operacje na strukturze bazy - tworzenie, modyfikowanie i usuwanie tabel

-- tworzenie tabel
CREATE TABLE if not exists pracownicy (         -- CREATE TABLE(stworzenie tabeli) if not exists(jak tabela juz istnieje, nic nie robi zamiast dawac blad) nazwa_tabeli
    id SERIAL PRIMARY KEY,                      -- id primary key -- unikalna i niepusta wartosc, SERIAL sam nadaje kolejne numery 1, 2, 3...
    imie VARCHAR(50) NOT NULL,                  -- imie (str) 50 zn -- NOT NULL -- nie dopuszcza stworzenia rekordu bez podania wartosci
    nazwisko VARCHAR(50) NOT NULL,              -- nazwisko (str) 50 -- NOT NULL
    email VARCHAR(100) UNIQUE,                  -- email -- unique -- unikalna wartosc inaczej wywala
    wiek INTEGER,                               -- wiek - (int) integer liczba calkowita
    stanowisko VARCHAR(100),                    -- stanowisko (str) do 100 znakow
    pensja DECIMAL(10, 2),                      -- pensja liczba dziesietna, 10 cyfr, w tym 2 po przecinku, dokladna (nie float)
    data_zatrudnienia DATE DEFAULT CURRENT_DATE -- format daty -- default current date (dzisiejsza data)
);

-- Modyfikowanie tabel
-- Dodawanie kolumny
alter table pracownicy add column if not exists dzial_id INTEGER;
alter table pracownicy add column if not exists opis VARCHAR(100) default 'CZLOWIEK';


select * from pracownicy;

-- Usuwanie kolumny
alter table pracownicy drop column dzial_id; -- jak nie ma kolumny to SQL Error [42703]: BŁĄD: kolumna "dzial_id" relacji "pracownicy" nie istnieje

--Zmiana nazwy kolumny
alter table pracownicy rename column opis to rasa;


-- Truncate - szybkie wyczyszczenie tabeli
truncate table pracownicy;

select * from pracownicy;

-- Drop -- wywalanie tabeli
drop table if exists pracownicy;


-- TABELA: szkolenie_users (logowanie do aplikacji)
CREATE TABLE IF NOT EXISTS szkolenie_users (
    id SERIAL PRIMARY KEY,
    imie VARCHAR(50) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    haslo VARCHAR(255) NOT NULL,
    data_rejestracji TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- TABELA: szkolenie_todos (zadania przypisane do uzytkownika)
CREATE TABLE IF NOT EXISTS szkolenie_todos (
    id SERIAL PRIMARY KEY,
    tytul VARCHAR(200) NOT NULL,
    opis TEXT,
    wykonane BOOLEAN DEFAULT FALSE,
    data_dodania TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    uzytkownik_id INTEGER REFERENCES szkolenie_users(id) ON DELETE CASCADE
);


SELECT * FROM szkolenie_users;
SELECT * FROM szkolenie_todos;

-- Uzytkownik testowy
INSERT INTO szkolenie_users (imie, email, haslo) VALUES
    ('Anna', 'anna@test.pl', 'haslo123');

-- Zadania testowe dla Anny (uzytkownik_id = 1)
INSERT INTO szkolenie_todos (tytul, opis, uzytkownik_id) VALUES
    ('Kupic mleko', 'Z Biedronki, 2 kartony', 1),
    ('Nauczyc sie Flask', 'Routing, szablony, formularze, baza danych', 1),
    ('Zadzwonic do lekarza', 'Umowic wizyte na piatek', 1),
    ('Zrobic pranie', NULL, 1),
    ('Oddac ksiazke do biblioteki', 'Na Dlugiej 15', 1);
