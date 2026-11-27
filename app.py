from flask import Flask, render_template, request, redirect, session, url_for
from data import kontakter, bakevarer, drikker, menydag
from datetime import datetime
import mysql.connector

app = Flask(__name__)
app.secret_key = "hemmelig-nok"

def get_conn():
    return mysql.connector.connect(
        host="172.20.128.35",
        user="tester",
        password="tester",
        database="kantinelogin"
    )

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/meny")
def meny():
    now = datetime.now()
    liste = now.weekday()
    if liste >= 5:
        liste = 0
    count = liste+1 
    nyliste = []
    i = 1 
    while i <= 4:
        if count > 4:
            count = 0
        nyliste.append(menydag[count])
        count+=1
        i+=1 

    return render_template("meny.html", menyliste = menydag, dagnummer = liste, videreliste = nyliste)

@app.route("/kontakt")
def kontakt():
    return render_template("kontakt.html", epost = kontakter["epost"], nummer = kontakter["nummer"])

@app.route("/varer")
def varer():
    return render_template("varer.html", bake = bakevarer, drikke = drikker)

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        brukernavn = request.form["brukernavn"]
        passord = request.form["passord"]

        conn = get_conn()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO brukere (brukernavn, passord) VALUES (%s, %s)",
            (brukernavn, passord)
        )
        conn.commit()
        cur.close()
        conn.close()
        return redirect("/login")

    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    feil = None
    if request.method == "POST":
        brukernavnn = request.form["brukernavn"]
        passord = request.form["passord"]

        conn = get_conn()
        cur = conn.cursor()
        cur.execute(
            "SELECT brukernavn FROM brukere WHERE brukernavn=%s AND passord=%s",
            (brukernavnn, passord)
        )
        user = cur.fetchone()
        cur.close()
        conn.close()

        if user:
            session["brukernavn"] = user[0]
            return redirect(url_for("index", brukernavn = brukernavnn))
        else:
            feil = "Feil brukernavn eller passord"

    return render_template("login.html", feil=feil)

if __name__ == "__main__":
    app.run()