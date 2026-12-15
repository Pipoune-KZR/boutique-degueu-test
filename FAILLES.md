# Failles et défauts volontaires

## Sécurité

| Faille | Où | CWE | Correction |
|---|---|---|---|
| Injection SQL | `app.py` : `login`, `recherche`, `produit` | CWE-89 | Requêtes préparées avec `?` |
| XSS réfléchi | `app.py` : `recherche`, `produit`, `login` | CWE-79 | Templates Jinja2 (échappement automatique) |
| XSS stocké | `app.py` : commentaires affichés dans `produit` | CWE-79 | Idem |
| Injection de commande | `app.py` : `ping` | CWE-78 | Supprimer la page, ou `subprocess.run([...])` avec une liste d'hôtes autorisés |
| Lecture de fichiers | `app.py` : `telecharger` | CWE-22 | `send_from_directory` |
| Redirection ouverte | `app.py` : `retour` | CWE-601 | N'accepter que des chemins internes connus |
| Accès admin par un cookie modifiable | `app.py` : `admin` | CWE-639 | Session Flask signée, rôle lu en base |
| Secrets dans le code | `app.py` : `secret_key`, `ADMIN_PASSWORD` | CWE-798 | Variables d'environnement |
| Mots de passe en MD5 | `utils.py`, `db.py` | CWE-916 | `werkzeug.security.generate_password_hash` |
| Jeton prévisible | `app.py` : `login` | CWE-338 | Module `secrets` |
| Mot de passe écrit dans les logs | `app.py` : `login` | CWE-532 | Supprimer le `print` |
| Cookies sans `HttpOnly`, `Secure`, `SameSite` | `app.py` : `login` | CWE-1004, CWE-614, CWE-1275 | Ajouter ces options |
| Pas de protection CSRF | formulaires | CWE-352 | Flask-WTF |
| Mode debug actif | `app.py` : dernière ligne | CWE-489 | `debug=False` |
| Certificat TLS non vérifié | `utils.py` : `verifier_stock` | CWE-295 | Retirer `verify=False` |
| Conteneur lancé en root | `Dockerfile` | CWE-250 | Ajouter un `USER` |
| Dépendances anciennes | `requirements.txt` | CWE-1395 | Mettre à jour (Dependabot) |

## Qualité

- Imports inutilisés (`sqlite3`, `json`) dans `app.py`
- `calcul_prix` : `if` trop imbriqués, paramètres inutilisés, condition répétée (`qte > 10 or qte > 10`), deux branches identiques, code mort après `return`, code commenté
- `prix_ttc_clavier` et `prix_ttc_souris` : copier-coller
- `except:` sans type d'erreur, et erreur ignorée dans `verifier_stock`
- `== None` au lieu de `is None`
- Connexions SQLite et fichier jamais fermés
- Une seule fonction testée

## Tester à la main

| Faille | Saisie |
|---|---|
| Injection SQL | Connexion avec le login `admin' --` et n'importe quel mot de passe |
| XSS | Recherche de `<script>alert(1)</script>` |
| Commande | `/ping?host=localhost; id` |
| Lecture de fichiers | `/telecharger?fichier=../../etc/passwd` |
