## Résumé

Site web d'Orange County Lettings, en ligne sur https://oc-lettings-ugf6.onrender.com

Documentation complète : https://lettings-app.readthedocs.io/fr/latest/

## Développement local

### Prérequis

- Compte GitHub avec accès en lecture à ce repository
- Git CLI
- SQLite3 CLI
- Interpréteur Python, version 3.12 ou supérieure (requise par Django 6)
- Docker, pour construire et lancer l'image de l'application (facultatif en développement)

Dans le reste de la documentation sur le développement local, il est supposé que la commande `python` de votre OS shell exécute l'interpréteur Python ci-dessus (à moins qu'un environnement virtuel ne soit activé).

### macOS / Linux

#### Cloner le repository

- `cd /path/to/put/project/in`
- `git clone https://github.com/Volgar3/OC_P13.git`

#### Créer l'environnement virtuel

- `cd /path/to/Python-OC-Lettings-FR`
- `python -m venv venv`
- `apt-get install python3-venv` (Si l'étape précédente comporte des erreurs avec un paquet non trouvé sur Ubuntu)
- Activer l'environnement `source venv/bin/activate`
- Confirmer que la commande `python` exécute l'interpréteur Python dans l'environnement virtuel
`which python`
- Confirmer que la version de l'interpréteur Python est la version 3.12 ou supérieure `python --version`
- Confirmer que la commande `pip` exécute l'exécutable pip dans l'environnement virtuel, `which pip`
- Pour désactiver l'environnement, `deactivate`

#### Configurer les variables d'environnement

Les secrets et les réglages qui dépendent de la machine ne sont pas écrits dans le code : ils sont lus dans un fichier `.env` à la racine du projet. Ce fichier n'est jamais commité (il est dans le `.gitignore`).

- `cd /path/to/Python-OC-Lettings-FR`
- Copier le modèle : `cp .env.example .env`
- Générer une clé secrète et la coller dans `SECRET_KEY` :
  `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"`
- Compléter les autres variables :

| Variable | Rôle | Exemple en local |
|---|---|---|
| `SECRET_KEY` | Clé secrète Django (obligatoire) | valeur générée ci-dessus |
| `DEBUG` | Mode debug : `True` en local, `False` en production | `True` |
| `ALLOWED_HOSTS` | Noms de domaine autorisés, séparés par des virgules | `localhost,127.0.0.1` |
| `SENTRY_DSN` | DSN du projet Sentry. Vide : Sentry est désactivé | voir « Sentry et logs » |
| `LOG_LEVEL` | Niveau minimal des logs affichés dans la console | `INFO` |

#### Exécuter le site

- `cd /path/to/Python-OC-Lettings-FR`
- `source venv/bin/activate`
- `pip install --requirement requirements.txt`
- `python manage.py runserver`
- Aller sur `http://localhost:8000` dans un navigateur.
- Confirmer que le site fonctionne et qu'il est possible de naviguer (vous devriez voir plusieurs profils et locations).

#### Sentry et logs

L'application envoie ses erreurs et ses logs à [Sentry](https://sentry.io).

Configuration :

- Créer un compte sur sentry.io, puis un projet de plateforme **Django** (produits « Error monitoring » et « Logging »).
- Récupérer le DSN du projet (*Settings > Projects > nom du projet > Client Keys (DSN)*) et le coller dans la variable `SENTRY_DSN` du fichier `.env`.
- Relancer le serveur.

Fonctionnement :

- Les exceptions non gérées (erreurs 500) remontent automatiquement dans *Issues*.
- Les logs de niveau `INFO` et plus sont envoyés dans *Explore > Logs* et joints comme contexte aux erreurs.
- Les logs de niveau `ERROR` et plus créent en plus une issue dans *Issues*.
- Les logs s'affichent aussi dans le terminal du serveur, à partir du niveau défini par `LOG_LEVEL`.
- Sentry est désactivé si `SENTRY_DSN` est vide, et pendant l'exécution des tests.
- L'environnement est `development` si `DEBUG=True`, `production` sinon.

Vérifier que Sentry reçoit bien les événements :

- `python manage.py shell -c "import logging; logging.getLogger('test').error('Test Sentry')"`
- Le message doit apparaître dans *Issues* sur sentry.io après quelques secondes.

#### Linting

- `cd /path/to/Python-OC-Lettings-FR`
- `source venv/bin/activate`
- `flake8`

#### Tests unitaires

- `cd /path/to/Python-OC-Lettings-FR`
- `source venv/bin/activate`
- `pytest`
- Avec la couverture de code : `pytest --cov` (la commande échoue si la couverture passe sous 80 %)

#### Base de données

- `cd /path/to/Python-OC-Lettings-FR`
- Ouvrir une session shell `sqlite3`
- Se connecter à la base de données `.open oc-lettings-site.sqlite3`
- Afficher les tables dans la base de données `.tables`
- Afficher les colonnes dans le tableau des profils, `pragma table_info(profiles_profile);`
- Lancer une requête sur la table des profils, `select user_id, favorite_city from
  profiles_profile where favorite_city like 'B%';`
- `.quit` pour quitter

#### Panel d'administration

- Aller sur `http://localhost:8000/admin`
- Créer un compte administrateur : `python manage.py createsuperuser`
- Se connecter avec ce compte

### Windows

Utilisation de PowerShell, comme ci-dessus sauf :

- Pour activer l'environnement virtuel, `.\venv\Scripts\Activate.ps1` 
- Remplacer `which <my-command>` par `(Get-Command <my-command>).Path`
- Pour créer le fichier `.env`, `Copy-Item .env.example .env`

## Déploiement

### Vue d'ensemble

Le déploiement est entièrement automatisé par un pipeline CI/CD GitHub Actions, défini dans `.github/workflows/ci-cd.yml`.

```
push / pull request ──► 1. Lint et tests ──► 2. Build et push Docker ──► 3. Déploiement Render
                         (toutes branches)     (main uniquement)           (main uniquement)
```

| Job | Déclenchement | Rôle |
|---|---|---|
| **Lint et tests** (CI) | Chaque push, sur toutes les branches, et chaque pull request | `flake8`, puis `pytest --cov` : échoue si un test échoue ou si la couverture passe sous 80 % |
| **Build et push de l'image Docker** (CD) | Push sur `main`, si les tests passent | Construit l'image et la pousse sur Docker Hub avec deux tags : `latest` et le hash du commit |
| **Déploiement sur Render** (CD) | Push sur `main`, si l'image a été poussée | Appelle le Deploy Hook de Render, qui récupère l'image `latest` et la met en ligne |

Chaque job ne démarre que si le précédent a réussi : un code qui ne passe pas les tests n'est jamais publié ni déployé. Sur une autre branche que `main`, seuls les tests tournent.

Pour déployer une modification : la pousser sur une branche, ouvrir une pull request vers `main`, puis la merger. Le site est mis à jour automatiquement en quelques minutes.

### Prérequis

- Un compte [Docker Hub](https://hub.docker.com)
- Un compte [Render](https://render.com)
- Un compte [Sentry](https://sentry.io) (voir « Sentry et logs »)

### Configuration des secrets GitHub

Dans le repository GitHub : *Settings > Secrets and variables > Actions > New repository secret*.

| Secret | Valeur | Utilisé par |
|---|---|---|
| `DOCKERHUB_USERNAME` | Nom d'utilisateur Docker Hub | Build et push Docker |
| `DOCKERHUB_TOKEN` | Token Docker Hub avec les droits *Read & Write* (*Account settings > Personal access tokens*) | Build et push Docker |
| `RENDER_DEPLOY_HOOK_URL` | URL du Deploy Hook du service Render (*Settings > Deploy Hook*) | Déploiement Render |

Ces valeurs sont secrètes : elles ne doivent jamais apparaître dans le code. GitHub les masque dans les logs du pipeline.

### Lancer l'image Docker en local

L'image utilise `gunicorn` comme serveur web et `whitenoise` pour servir les fichiers statiques. Les variables d'environnement ne sont pas incluses dans l'image : elles sont fournies au lancement.

Depuis le code source :

- `cd /path/to/Python-OC-Lettings-FR`
- `docker build -t oc-lettings .`
- `docker run --env-file .env -p 8001:8000 oc-lettings`
- Aller sur `http://127.0.0.1:8001`

Depuis l'image publiée sur Docker Hub, en une seule commande (`<tag>` = `latest` ou le hash d'un commit) :

- `docker run --env-file .env -p 8001:8000 volgar3/oc-lettings:<tag>`

Pour vérifier le comportement de production, ajouter `-e DEBUG=False` : les pages d'erreur personnalisées et les fichiers statiques servis par `whitenoise` sont alors utilisés.

### Configuration de Render

Le site est hébergé sur Render, à partir de l'image publiée sur Docker Hub (Render ne reconstruit pas le code lui-même).

Création du service :

- *New > Web Service > Existing Image*
- Image URL : `docker.io/volgar3/oc-lettings:latest`
- Region : Frankfurt (EU Central), Instance type : Free

Variables d'environnement (*Environment*) :

| Variable | Valeur en production |
|---|---|
| `SECRET_KEY` | Une clé dédiée à la production, différente de la clé locale |
| `DEBUG` | `False` |
| `ALLOWED_HOSTS` | L'adresse du service, sans `https://` : `oc-lettings-ugf6.onrender.com` |
| `SENTRY_DSN` | Le DSN du projet Sentry |
| `LOG_LEVEL` | `INFO` |

Render fournit la variable `PORT`, lue par le `Dockerfile` : il n'est pas nécessaire de la définir.

Remarques :

- L'instance gratuite se met en veille après 15 minutes d'inactivité : la première requête suivante peut prendre une cinquantaine de secondes.
- La base SQLite fait partie de l'image et l'instance gratuite n'a pas de disque persistant : les données modifiées en ligne (via l'admin) sont perdues à chaque déploiement.
