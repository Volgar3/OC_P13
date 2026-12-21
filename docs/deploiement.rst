Déploiement et gestion
======================

Pipeline CI/CD
--------------

Le déploiement est automatisé par GitHub Actions (``.github/workflows/ci-cd.yml``).

.. code-block:: text

   push / PR ──► 1. Lint et tests ──► 2. Build et push Docker ──► 3. Déploiement Render
                 (toutes branches)    (main uniquement)          (main uniquement)

.. list-table::
   :header-rows: 1
   :widths: 25 30 45

   * - Job
     - Déclenchement
     - Rôle
   * - Lint et tests
     - Chaque push et pull request
     - ``flake8`` puis ``pytest --cov`` (échec sous 80 % de couverture)
   * - Build et push Docker
     - Push sur ``main``, si les tests passent
     - Construit l'image (amd64 et arm64) et la pousse sur Docker Hub, avec les tags ``latest`` et hash du commit
   * - Déploiement Render
     - Push sur ``main``, si l'image est poussée
     - Appelle le Deploy Hook de Render, qui met en ligne l'image ``latest``

Un code qui ne passe pas les tests n'est jamais publié ni déployé.

**Déployer une modification** : pousser sur une branche, ouvrir une pull request vers ``main``, puis la merger.

Prérequis
---------

* Un compte Docker Hub
* Un compte Render
* Un compte Sentry

Secrets GitHub
--------------

Dans le repository : *Settings > Secrets and variables > Actions*.

.. list-table::
   :header-rows: 1
   :widths: 35 65

   * - Secret
     - Valeur
   * - ``DOCKERHUB_USERNAME``
     - Nom d'utilisateur Docker Hub
   * - ``DOCKERHUB_TOKEN``
     - Token Docker Hub avec les droits *Read & Write*
   * - ``RENDER_DEPLOY_HOOK_URL``
     - URL du Deploy Hook du service Render (*Settings > Deploy Hook*)

Configuration de Render
-----------------------

Création du service : *New > Web Service > Existing Image*, image ``docker.io/volgar3/oc-lettings:latest``.

Le déploiement automatique de Render est désactivé : seul le pipeline déclenche un déploiement.

Variables d'environnement (*Environment*) :

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Variable
     - Valeur en production
   * - ``SECRET_KEY``
     - Clé dédiée à la production
   * - ``DEBUG``
     - ``False``
   * - ``ALLOWED_HOSTS``
     - ``oc-lettings-ugf6.onrender.com``
   * - ``SENTRY_DSN``
     - DSN du projet Sentry
   * - ``LOG_LEVEL``
     - ``INFO``

Render fournit lui-même la variable ``PORT``.

Image Docker
------------

L'image utilise Gunicorn comme serveur web et WhiteNoise pour les fichiers statiques.
Les variables d'environnement ne sont pas incluses : elles sont fournies au lancement.

.. code-block:: bash

   # Construire et lancer depuis le code
   docker build -t oc-lettings .
   docker run --env-file .env -p 8001:8000 oc-lettings

   # Lancer depuis Docker Hub (<tag> = latest ou hash d'un commit)
   docker run --env-file .env -p 8001:8000 volgar3/oc-lettings:<tag>

Ajouter ``-e DEBUG=False`` pour reproduire le comportement de production.

Surveillance avec Sentry
------------------------

* Les erreurs 500 remontent automatiquement dans *Issues*.
* Les logs ``INFO`` et plus sont envoyés dans *Explore > Logs*.
* Les logs ``ERROR`` et plus créent une issue.
* Sentry est désactivé si ``SENTRY_DSN`` est vide, et pendant les tests.
* Environnement : ``development`` si ``DEBUG=True``, ``production`` sinon.

Tester l'envoi :

.. code-block:: bash

   python manage.py shell -c "import logging; logging.getLogger('test').error('Test Sentry')"

Limites de l'offre gratuite Render
----------------------------------

* Mise en veille après 15 minutes d'inactivité : la première requête peut prendre environ 50 secondes.
* Pas de disque persistant : les données modifiées en ligne sont perdues à chaque déploiement.

Documentation
-------------

La documentation est générée par Sphinx et publiée sur Read The Docs, qui la reconstruit à chaque push.

Générer la documentation en local :

.. code-block:: bash

   pip install -r docs/requirements.txt
   sphinx-build -W -b html docs docs/_build/html
