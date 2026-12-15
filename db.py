import sqlite3
import hashlib

DB = "boutique.db"


def get_db():
    return sqlite3.connect(DB)


def init_db():
    db = sqlite3.connect(DB)
    db.execute("DROP TABLE IF EXISTS users")
    db.execute("DROP TABLE IF EXISTS produits")
    db.execute("DROP TABLE IF EXISTS commentaires")
    db.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, login TEXT, mdp TEXT, role TEXT)")
    db.execute("CREATE TABLE produits (id INTEGER PRIMARY KEY, nom TEXT, prix REAL)")
    db.execute("CREATE TABLE commentaires (id INTEGER PRIMARY KEY, produit_id INTEGER, auteur TEXT, texte TEXT)")
    db.execute("INSERT INTO users (login, mdp, role) VALUES ('admin', '" + hashlib.md5("admin123".encode()).hexdigest() + "', 'admin')")
    db.execute("INSERT INTO users (login, mdp, role) VALUES ('bob', '" + hashlib.md5("azerty".encode()).hexdigest() + "', 'client')")
    db.execute("INSERT INTO produits (nom, prix) VALUES ('Clavier', 49.9)")
    db.execute("INSERT INTO produits (nom, prix) VALUES ('Souris', 19.9)")
    db.execute("INSERT INTO produits (nom, prix) VALUES ('Ecran', 189.0)")
    db.execute("INSERT INTO commentaires (produit_id, auteur, texte) VALUES (1, 'bob', 'Tres bon clavier')")
    db.commit()
