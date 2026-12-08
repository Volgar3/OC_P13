"""Supprime les anciens modèles une fois leurs données copiées dans lettings et profiles."""

from django.db import migrations


class Migration(migrations.Migration):

    # Les migrations de copie doivent passer AVANT la suppression,
    # y compris sur une base vierge (CI, Docker).
    dependencies = [
        ('oc_lettings_site', '0001_initial'),
        ('lettings', '0002_copy_data'),
        ('profiles', '0002_copy_data'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='letting',
            name='address',
        ),
        migrations.RemoveField(
            model_name='profile',
            name='user',
        ),
        migrations.DeleteModel(
            name='Address',
        ),
        migrations.DeleteModel(
            name='Letting',
        ),
        migrations.DeleteModel(
            name='Profile',
        ),
    ]
