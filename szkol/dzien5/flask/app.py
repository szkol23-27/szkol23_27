# struktura projektu na start, reszta szablonow dochodzi w trakcie
# moj_projekt/
#     app.py
#     templates/
#         base.html
#         index.html
#         lista.html

# Tworzymy srodowisko wirtualne w folderze z app.py

import psycopg2
from psycopg2.extras import RealDictCursor
from flask import Flask, render_template, request, redirect, url_for, session
from functools import wraps

def login_required(f): ## Dekorator 
    @wraps(f)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return wrapper

app = Flask(__name__)
app.secret_key = "tajny_klucz_12345" #

def get_db():
    conn = psycopg2.connect(
        host="localhost",
        dbname="szkolenie",
        user="postgres",
        password="postgres"
    )
    cur = conn.cursor(cursor_factory=RealDictCursor)
    return conn, cur

@app.route("/")
@login_required
def strona_glowna():
    # if 'user_id' not in session:
    #     return redirect(url_for("login"))

    conn, cur = get_db()
    cur.execute(
        "SELECT * FROM szkolenie_todos WHERE uzytkownik_id = %s ORDER BY data_dodania DESC",
        (session["user_id"],)
    )
    zadania = cur.fetchall()
    cur.close()
    conn.close()

    return  render_template("index.html", zadania=zadania)

# CRUD - CREATE READ UPDATE DELETE

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get('email','')
        haslo = request.form.get('haslo','')

        conn, cur = get_db()
        cur.execute(
            "SELECT id, imie FROM szkolenie_users WHERE email = %s AND haslo = %s",
            (email, haslo)
        )
        user = cur.fetchone()
        cur.close()
        conn.close()

        if user:
            session['user_id'] = user['id']
            session['user_imie'] = user['imie']
            return redirect(url_for("strona_glowna"))
        else:
            return render_template("login.html", blad='Bledny email lub haslo!')

    return render_template("login.html")

@app.route("/wyloguj")
def wyloguj():
    session.clear()
    return redirect(url_for("login"))



@app.route('/dodaj', methods=["GET","POST"])
def dodaj():
    if 'user_id' not in session:
            return redirect(url_for("login"))
    
    if request.method == "POST":
            tytul = request.form.get('tytul','')
            opis = request.form.get('opis','')

            if tytul:
                conn, cur = get_db()
                cur.execute(
                    "INSERT INTO szkolenie_todos (tytul, opis, uzytkownik_id) VALUES (%s, %s, %s)",
                    (tytul, opis if opis else None, session["user_id"])
                )
                conn.commit()
                cur.close()
                conn.close()

            return redirect(url_for("strona_glowna"))
    return render_template("dodaj.html")

@app.route('/wykonane/<int:id>',methods=['GET','POST'])
def wykonane(id):
    if 'user_id' not in session:
                return redirect(url_for("login"))
    
    conn, cur = get_db()
    cur.execute(
        "UPDATE szkolenie_todos SET wykonane = true WHERE id = %s AND uzytkownik_id = %s",
        (id, session["user_id"])
    )

    conn.commit()
    cur.close()
    conn.close()
    return redirect(url_for('strona_glowna'))

@app.route('/edytuj/<int:id>', methods=['GET','POST'])
def edytuj(id):
    if 'user_id' not in session:
            return redirect(url_for("login"))

    conn, cur = get_db()
    if request.method == "POST":
        tytul = request.form.get('tytul','')
        opis = request.form.get('opis','')

        if tytul:
            cur.execute(
                "UPDATE szkolenie_todos SET tytul = %s, opis = %s WHERE id = %s AND uzytkownik_id = %s",
            (tytul, opis if opis else None, id, session["user_id"])
            )
            conn.commit()
            cur.close()
            conn.close()
            return redirect(url_for("strona_glowna"))

    cur.execute(
        "SELECT * FROM szkolenie_todos WHERE id = %s AND uzytkownik_id = %s",
        (id, session["user_id"])
    )
    zadanie = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()

    if not zadanie:
        return redirect(url_for("strona_glowna"))
    
    return render_template("edytuj.html", zadanie=zadanie)



@app.route("/usun/<int:id>", methods=['GET','POST'])
def usun(id):
    if 'user_id' not in session:
        return redirect(url_for("login"))
    conn, cur = get_db()
    if request.method == "POST":

        cur.execute(
            "DELETE FROM szkolenie_todos WHERE id = %s AND uzytkownik_id = %s",
            (id, session["user_id"])
        )
        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for("strona_glowna"))

    
    cur.execute(
        "SELECT * FROM szkolenie_todos WHERE id = %s AND uzytkownik_id = %s",
        (id, session["user_id"])
    )
    zadanie = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()

    if not zadanie:
        return redirect(url_for("strona_glowna"))
    return render_template("usun.html", zadanie=zadanie)


    
# bootstrap --> szybkie stylowanie 
# <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
# <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>


@app.route('/lista')
def lista():
    if 'user_id' not in session:
            return redirect(url_for("login"))
    produkty = ['Laptop','Mysz','Monitor','Klawiatura']
    return render_template("lista.html",produkty=produkty,tytul="Produkty")

@app.route('/slownik')
def slownik():
    ceny = {3500: 'Laptop',50:'Mysz',1200:'Monitor'}
    return render_template("slownik.html",ceny=ceny,tytul="Cennik")

@app.route('/krotka')
@login_required
def krotka():
    kategorie = ("Elektronika","AGD",'Ogrod',"Sport")
    return render_template("krotka.html",kategorie=kategorie,tytul="Kategorie")

# @app.route('/o-nas')
# def strona_glowna():
#     return "<h1>Tu sa nasze informacje o firmie</h1>"
#AssertionError: View function mapping is overwriting an existing endpoint function: strona_glowna

@app.route('/o-nas')
def o_nas():
    return "<h1>Tu sa nasze informacje o firmie</h1>"

@app.route('/test/kontakt')
def kontakt():
    return "Mail --> 'kontakt@gmail.com'"

# Dynamiczne parametry 
@app.route('/test/uzytkownik/<imie>')
def test_profil(imie):
    return f"<h1>Profil: {imie} </h1>"

@app.route('/test/pokaz_post/<int:post_id>')
def test_pokaz_post(post_id):
    return f"<h1>Post numer: {post_id} </h1>"

# Odczyt parametrow z paska ULR
# http://127.0.0.1:5000/test_szukaj?fraza=python&strona=2
@app.route('/test_szukaj')
def test_szukaj():
    fraza = request.args.get('fraza',"")
    strona = request.args.get('strona',1, type=int)
    return f"<h1>Szukasz: {fraza}, strona {strona} </h1>"



if __name__ == "__main__":
    app.run(debug=True)
