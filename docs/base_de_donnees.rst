Base de données et modèles
==========================

Le projet utilise une base SQLite : ``oc-lettings-site.sqlite3``, à la racine du projet.

Schéma
------

.. code-block:: text

   Address  1 ──── 1  Letting
   User     1 ──── 1  Profile

* Une location (``Letting``) a une seule adresse (``Address``).
* Un profil (``Profile``) est rattaché à un seul utilisateur Django (``User``).
* La suppression d'une adresse ou d'un utilisateur supprime la location ou le profil associé.

Application ``lettings``
------------------------

**Address** (table ``lettings_address``) : adresse postale d'une location.

.. list-table::
   :header-rows: 1
   :widths: 25 30 45

   * - Champ
     - Type
     - Contrainte
   * - ``number``
     - Entier positif
     - 9999 maximum
   * - ``street``
     - Texte
     - 64 caractères maximum
   * - ``city``
     - Texte
     - 64 caractères maximum
   * - ``state``
     - Texte
     - Exactement 2 caractères (ex. ``CA``)
   * - ``zip_code``
     - Entier positif
     - 99999 maximum
   * - ``country_iso_code``
     - Texte
     - Exactement 3 caractères (ex. ``USA``)

**Letting** (table ``lettings_letting``) : bien proposé à la location.

.. list-table::
   :header-rows: 1
   :widths: 25 30 45

   * - Champ
     - Type
     - Contrainte
   * - ``title``
     - Texte
     - 256 caractères maximum
   * - ``address``
     - OneToOne vers ``Address``
     - Supprimé avec l'adresse

Application ``profiles``
------------------------

**Profile** (table ``profiles_profile``) : profil d'un utilisateur.

.. list-table::
   :header-rows: 1
   :widths: 25 30 45

   * - Champ
     - Type
     - Contrainte
   * - ``user``
     - OneToOne vers ``User``
     - Supprimé avec l'utilisateur
   * - ``favorite_city``
     - Texte
     - 64 caractères maximum, facultatif

Consulter la base
-----------------

.. code-block:: bash

   sqlite3 oc-lettings-site.sqlite3

.. code-block:: sql

   .tables
   pragma table_info(profiles_profile);
   select user_id, favorite_city from profiles_profile where favorite_city like 'B%';
   .quit
