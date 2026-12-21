Technologies utilisées
======================

Application
-----------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Technologie
     - Usage
   * - Python 3.14
     - Langage du projet
   * - Django 6.1
     - Framework web
   * - SQLite
     - Base de données
   * - python-dotenv
     - Lecture des variables d'environnement depuis le fichier ``.env``
   * - HTML, CSS, Bootstrap
     - Templates et mise en forme des pages

Qualité
-------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Outil
     - Usage
   * - flake8
     - Linting (longueur de ligne maximale : 99)
   * - pytest, pytest-django
     - Tests unitaires
   * - pytest-cov
     - Mesure de la couverture de code

Production et surveillance
--------------------------

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Outil
     - Usage
   * - Gunicorn
     - Serveur web de production
   * - WhiteNoise
     - Service des fichiers statiques en production
   * - Sentry
     - Suivi des erreurs et des logs
   * - Docker, Docker Hub
     - Conteneurisation et stockage des images
   * - GitHub Actions
     - Pipeline CI/CD
   * - Render
     - Hébergement du site
   * - Sphinx, Read The Docs
     - Documentation
