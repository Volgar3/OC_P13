"""Models of the profiles app: user profiles."""

from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    """
    Profile attached to a site user.

    Attributes:
        user (User): The Django user this profile belongs to (one profile per user).
        favorite_city (str): The user's favorite city (optional).
    """

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    favorite_city = models.CharField(max_length=64, blank=True)

    def __str__(self):
        """
        Return a short representation of the profile.

        Returns:
            str: The username of the related user.
        """
        return self.user.username
