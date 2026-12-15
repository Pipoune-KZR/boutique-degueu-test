import hashlib
import requests


def hash_mdp(mdp):
    return hashlib.md5(mdp.encode()).hexdigest()


def page(titre, contenu):
    return """<html><head><title>""" + titre + """</title></head><body>
    <h1>Boutique</h1>
    <a href='/'>Accueil</a> <a href='/login'>Connexion</a> <a href='/admin'>Admin</a>
    <a href='/ping?host=localhost'>Ping</a> <a href='/telecharger?fichier=cgv.txt'>CGV</a>
    <a href='/panier?prix=10&qte=2&client=normal&code=PROMO10'>Panier</a> <a href='/retour?url=/'>Retour</a>
    <form action='/recherche'><input name='q' placeholder='Rechercher'><button>OK</button></form>
    <hr>""" + contenu + """</body></html>"""


def calcul_prix(prix, qte, client, code, pays, livraison, options):
    total = prix * qte
    remise = 0
    if client == "vip":
        if qte > 10 or qte > 10:
            if code == "PROMO10":
                total = total * 0.7
            else:
                if code == "PROMO20":
                    total = total * 0.6
                else:
                    total = total * 0.8
        else:
            if code == "PROMO10":
                total = total * 0.8
            else:
                if code == "PROMO20":
                    total = total * 0.7
                else:
                    total = total * 0.9
    else:
        if client == "normal":
            if code == "PROMO10":
                total = total * 0.9
            else:
                if code == "PROMO20":
                    total = total * 0.8
                else:
                    total = total
    if pays == "FR":
        total = total * 1.2
    else:
        total = total * 1.2
    # if livraison:
    #     total = total + 5
    #     print("livraison ajoutee")
    return round(total, 2)
    print("prix calcule")


def prix_ttc_clavier(prix):
    tva = prix * 0.2
    total = prix + tva
    total = round(total, 2)
    print("Produit : clavier")
    print("Prix HT : " + str(prix))
    print("TVA : " + str(tva))
    print("Prix TTC : " + str(total))
    return total


def prix_ttc_souris(prix):
    tva = prix * 0.2
    total = prix + tva
    total = round(total, 2)
    print("Produit : souris")
    print("Prix HT : " + str(prix))
    print("TVA : " + str(tva))
    print("Prix TTC : " + str(total))
    return total


def verifier_stock(produit_id):
    try:
        r = requests.get("https://example.com/stock/" + str(produit_id), verify=False)
        return r.json()
    except:
        pass
