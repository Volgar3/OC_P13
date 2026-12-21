Démarrage rapide
================

Une fois l':doc:`installation` terminée, depuis la racine du projet et avec l'environnement virtuel activé :

Lancer le site
--------------

.. code-block:: bash

   python manage.py runserver

* Site : http://127.0.0.1:8000
* Administration : http://127.0.0.1:8000/admin

Pour accéder à l'administration, créer d'abord un compte administrateur :

.. code-block:: bash

   python manage.py createsuperuser

La base SQLite ``oc-lettings-site.sqlite3`` est fournie avec des données d'exemple : aucune migration n'est nécessaire.

Lancer les tests
----------------

.. code-block:: bash

   pytest            # tests unitaires
   pytest --cov      # avec la couverture (échoue sous 80 %)

Vérifier la qualité du code
---------------------------

.. code-block:: bash

   flake8

Lancer le site avec Docker
--------------------------

Sans installer Python, à partir de l'image publiée sur Docker Hub :

.. code-block:: bash

   docker run --env-file .env -p 8001:8000 volgar3/oc-lettings:latest

Le site est alors disponible sur http://127.0.0.1:8001.
