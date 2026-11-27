from flask import Flask, render_template, request, redirect
from data import kontakter, bakevarer, drikker, menydag
from datetime import datetime
import mysql.connector

app = Flask(__name__)

def get_conn():
    return mysql.connector.connect(
        host="172.20.128.35",
        user="oskar",
        password="bigz",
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

if __name__ == "__main__":
    app.run()