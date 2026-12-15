# Boutique dégueu

Application **volontairement vulnérable**, faite pour s'entraîner avec SonarCloud et OWASP ZAP.

**Ne jamais la mettre en ligne**, et ne la lancer que dans Docker : une des failles permet d'exécuter des commandes.

## Lancer

    docker compose up -d --build

Puis ouvrir http://localhost:5000 (comptes de test : `admin` / `admin123` et `bob` / `azerty`).

La base est remise à zéro à chaque démarrage : `docker compose restart app`

## Tests

    docker compose exec app python -m pytest

## Arrêter

    docker compose down
