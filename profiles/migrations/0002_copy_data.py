"""Copie les profils de oc_lettings_site vers l'app profiles."""

from django.db import migrations


def copy_profiles(apps, schema_editor):
    """Copie chaque Profile en conservant son id et son utilisateur."""
    OldProfile = apps.get_model('oc_lettings_site', 'Profile')
    NewProfile = apps.get_model('profiles', 'Profile')

    for old in OldProfile.objects.all():
        NewProfile.objects.create(
            id=old.id,
            user_id=old.user_id,
            favorite_city=old.favorite_city,
        )


def delete_profiles(apps, schema_editor):
    """Annule la copie en vidant la nouvelle table (migration inverse)."""
    apps.get_model('profiles', 'Profile').objects.all().delete()


class Migration(migrations.Migration):

    dependencies = [
        ('profiles', '0001_initial'),
        ('oc_lettings_site', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(copy_profiles, delete_profiles),
    ]
