import os
import sqlite3
import random
import json
from flask import Flask, request, redirect, make_response

from db import get_db, init_db
from utils import calcul_prix, hash_mdp, page

app = Flask(__name__)
app.secret_key = "super-secret-123"

ADMIN_PASSWORD = "admin123"


@app.route("/")
def index():
    db = get_db()
    produits = db.execute("SELECT * FROM produits").fetchall()
    html = "<h2>Nos produits</h2><ul>"
    for p in produits:
        html += "<li><a href='/produit?id=" + str(p[0]) + "'>" + p[1] + "</a> - " + str(p[2]) + " EUR</li>"
    html += "</ul>"
    return page("Accueil", html)


@app.route("/recherche")
def recherche():
    q = request.args.get("q", "")
    db = get_db()
    produits = db.execute("SELECT * FROM produits WHERE nom LIKE '%" + q + "%'").fetchall()
    html = "<h2>Resultats pour : " + q + "</h2><ul>"
    for p in produits:
        html += "<li><a href='/produit?id=" + str(p[0]) + "'>" + p[1] + "</a> - " + str(p[2]) + " EUR</li>"
    html += "</ul>"
    return page("Recherche", html)


@app.route("/produit")
def produit():
    id = request.args.get("id", "1")
    db = get_db()
    p = db.execute("SELECT * FROM produits WHERE id = " + id).fetchone()
    if p == None:
        return page("Erreur", "Produit " + id + " introuvable"), 404
    coms = db.execute("SELECT * FROM commentaires WHERE produit_id = " + id).fetchall()
    html = "<h2>" + p[1] + "</h2><p>" + str(p[2]) + " EUR</p><h3>Commentaires</h3>"
    for c in coms:
        html += "<p><b>" + c[2] + "</b> : " + c[3] + "</p>"
    html += """<form method='POST' action='/commentaire'>
    <input type='hidden' name='produit_id' value='""" + str(p[0]) + """'>
    <input name='auteur' placeholder='Pseudo'>
    <input name='texte' placeholder='Commentaire'>
    <button>Envoyer</button></form>"""
    return page(p[1], html)


@app.route("/commentaire", methods=["POST"])
def commentaire():
    produit_id = request.form.get("produit_id", "1")
    auteur = request.form.get("auteur", "")
    texte = request.form.get("texte", "")
    db = get_db()
    db.execute("INSERT INTO commentaires (produit_id, auteur, texte) VALUES (?, ?, ?)", (produit_id, auteur, texte))
    db.commit()
    return redirect("/produit?id=" + produit_id)


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form.get("user", "")
        mdp = request.form.get("mdp", "")
        print("Connexion de " + user + " avec le mot de passe " + mdp)
        db = get_db()
        sql = "SELECT * FROM users WHERE login = '" + user + "' AND mdp = '" + hash_mdp(mdp) + "'"
        u = db.execute(sql).fetchone()
        if u != None:
            token = str(random.randint(100000, 999999))
            rep = make_response(page("Connecte", "Bienvenue " + u[1] + " (role : " + u[3] + ")"))
            rep.set_cookie("token", token)
            rep.set_cookie("role", u[3])
            return rep
        else:
            return page("Erreur", "Mauvais mot de passe pour " + user), 401
    return page("Connexion", """<form method='POST' action='/login'>
    <input name='user' placeholder='Login'>
    <input name='mdp' type='password' placeholder='Mot de passe'>
    <button>Connexion</button></form>""")


@app.route("/admin")
def admin():
    # TODO : faire une vraie verification un jour
    if request.cookies.get("role") == "admin" or request.args.get("mdp") == ADMIN_PASSWORD:
        db = get_db()
        html = "<h2>Utilisateurs</h2>"
        for u in db.execute("SELECT * FROM users").fetchall():
            html += "<p>" + u[1] + " / " + u[2] + " / " + u[3] + "</p>"
        return page("Admin", html)
    return page("Admin", "Acces refuse"), 403


@app.route("/ping")
def ping():
    host = request.args.get("host", "localhost")
    resultat = os.popen("ping -c 1 " + host + " 2>&1").read()
    return page("Ping", "<pre>" + resultat + "</pre>")


@app.route("/telecharger")
def telecharger():
    fichier = request.args.get("fichier", "cgv.txt")
    try:
        f = open("fichiers/" + fichier)
        contenu = f.read()
        return page("Fichier", "<pre>" + contenu + "</pre>")
    except:
        return page("Erreur", "Fichier introuvable"), 404


@app.route("/retour")
def retour():
    return redirect(request.args.get("url", "/"))


@app.route("/panier")
def panier():
    prix = float(request.args.get("prix", "10"))
    qte = int(request.args.get("qte", "1"))
    client = request.args.get("client", "normal")
    code = request.args.get("code", "")
    total = calcul_prix(prix, qte, client, code, "FR", False, None)
    return page("Panier", "<h2>Total : " + str(total) + " EUR</h2>")


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=True)
