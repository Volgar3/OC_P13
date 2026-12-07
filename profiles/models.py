from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    # TODO bloc 3 : related_name temporaire. L'ancien oc_lettings_site.Profile
    # réclame aussi l'accès inverse user.profile (conflit E304). Une fois
    # l'ancien modèle supprimé, retirer related_name (retour à user.profile).
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='new_profile')
    favorite_city = models.CharField(max_length=64, blank=True)

    def __str__(self):
        return self.user.username
