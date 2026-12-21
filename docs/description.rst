Description du projet
=====================

Orange County Lettings est une start-up de location de biens immobiliers.
Son site web permet de consulter les locations disponibles et les profils des utilisateurs.

Site en ligne : https://oc-lettings-ugf6.onrender.com

Code source : https://github.com/Volgar3/OC_P13

Fonctionnalités
---------------

* Consulter la liste des locations et le détail d'une location (titre et adresse).
* Consulter la liste des profils et le détail d'un profil (prénom, nom, e-mail, ville préférée).
* Gérer les données (locations, adresses, profils, utilisateurs) depuis l'interface d'administration Django.

Architecture
------------

Le projet est découpé en trois applications Django :

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Application
     - Rôle
   * - ``oc_lettings_site``
     - Configuration du projet (settings, URLs racines) et page d'accueil
   * - ``lettings``
     - Locations et adresses : modèles, vues, templates et tests
   * - ``profiles``
     - Profils utilisateurs : modèle, vues, templates et tests

Qualité et exploitation
-----------------------

* Code vérifié par ``flake8`` et couvert par des tests ``pytest`` (couverture minimale : 80 %).
* Erreurs et logs suivis avec Sentry.
* Déploiement automatisé : pipeline CI/CD GitHub Actions, image Docker, hébergement sur Render.
