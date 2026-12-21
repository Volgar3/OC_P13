Interfaces (vues et URLs)
=========================

Le site n'expose pas d'API : chaque URL renvoie une page HTML.

Routes
------

.. list-table::
   :header-rows: 1
   :widths: 25 25 25 25

   * - URL
     - Nom
     - Vue
     - Template
   * - ``/``
     - ``index``
     - ``oc_lettings_site.views.index``
     - ``index.html``
   * - ``/lettings/``
     - ``lettings:index``
     - ``lettings.views.index``
     - ``lettings/index.html``
   * - ``/lettings/<letting_id>/``
     - ``lettings:letting``
     - ``lettings.views.letting``
     - ``lettings/letting.html``
   * - ``/profiles/``
     - ``profiles:index``
     - ``profiles.views.index``
     - ``profiles/index.html``
   * - ``/profiles/<username>/``
     - ``profiles:profile``
     - ``profiles.views.profile``
     - ``profiles/profile.html``
   * - ``/admin/``
     - ``admin:index``
     - Admin Django
     - Admin Django

Vues
----

* ``index`` (accueil) : affiche la page d'accueil.
* ``lettings.views.index`` : liste toutes les locations.
* ``lettings.views.letting`` : affiche le titre et l'adresse d'une location.
* ``profiles.views.index`` : liste tous les profils.
* ``profiles.views.profile`` : affiche le nom, le prénom, l'e-mail et la ville préférée d'un utilisateur.

Les vues de détail utilisent ``get_object_or_404`` : un identifiant ou un nom d'utilisateur inconnu renvoie une erreur 404.

Pages d'erreur
--------------

.. list-table::
   :header-rows: 1
   :widths: 20 30 50

   * - Code
     - Template
     - Cas
   * - 404
     - ``templates/404.html``
     - Page ou objet introuvable
   * - 500
     - ``templates/500.html``
     - Erreur serveur (page autonome, sans héritage de ``base.html``)

Ces pages ne s'affichent qu'avec ``DEBUG=False`` ; en mode debug, Django affiche sa page de diagnostic.

Logs
----

Chaque vue écrit dans les logs :

* ``INFO`` : page affichée (liste ou détail) ;
* ``WARNING`` : location ou profil introuvable (404).

Voir :doc:`deploiement` pour la remontée des logs dans Sentry.
