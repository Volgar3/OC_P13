Installation
============

Prérequis
---------

* Git
* Python 3.12 ou supérieur (requis par Django 6)
* SQLite3 (facultatif, pour consulter la base en ligne de commande)
* Docker (facultatif, pour lancer l'image de l'application)

Cloner le repository
--------------------

.. code-block:: bash

   git clone https://github.com/Volgar3/OC_P13.git
   cd OC_P13

Créer l'environnement virtuel
-----------------------------

.. code-block:: bash

   python -m venv venv
   source venv/bin/activate

Sous Windows (PowerShell) : ``.\venv\Scripts\Activate.ps1``

Installer les dépendances
-------------------------

.. code-block:: bash

   pip install -r requirements.txt

Configurer les variables d'environnement
----------------------------------------

Les secrets ne sont pas écrits dans le code : ils sont lus dans un fichier ``.env`` à la racine du projet.
Ce fichier n'est jamais commité.

1. Copier le modèle :

   .. code-block:: bash

      cp .env.example .env

2. Générer une clé secrète et la coller dans ``SECRET_KEY`` :

   .. code-block:: bash

      python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"

3. Compléter les autres variables :

.. list-table::
   :header-rows: 1
   :widths: 20 50 30

   * - Variable
     - Rôle
     - Valeur en local
   * - ``SECRET_KEY``
     - Clé secrète Django (obligatoire)
     - Valeur générée
   * - ``DEBUG``
     - Mode debug
     - ``True``
   * - ``ALLOWED_HOSTS``
     - Domaines autorisés, séparés par des virgules
     - ``localhost,127.0.0.1``
   * - ``SENTRY_DSN``
     - DSN du projet Sentry. Vide : Sentry désactivé
     - Vide ou DSN du projet
   * - ``LOG_LEVEL``
     - Niveau minimal des logs affichés dans la console
     - ``INFO``
