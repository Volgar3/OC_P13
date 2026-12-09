"""Models of the lettings app: addresses and lettings."""

from django.db import models
from django.core.validators import MaxValueValidator, MinLengthValidator


class Address(models.Model):
    """
    Postal address of a letting.

    Attributes:
        number (int): Street number (max 9999).
        street (str): Street name.
        city (str): City name.
        state (str): Two-letter state code (e.g. "CA").
        zip_code (int): Zip code (max 99999).
        country_iso_code (str): Three-letter ISO country code (e.g. "USA").
    """

    number = models.PositiveIntegerField(validators=[MaxValueValidator(9999)])
    street = models.CharField(max_length=64)
    city = models.CharField(max_length=64)
    state = models.CharField(max_length=2, validators=[MinLengthValidator(2)])
    zip_code = models.PositiveIntegerField(validators=[MaxValueValidator(99999)])
    country_iso_code = models.CharField(max_length=3, validators=[MinLengthValidator(3)])

    class Meta:
        """Model options: correct plural name in the admin ("addresses")."""

        verbose_name_plural = 'addresses'

    def __str__(self):
        """
        Return a short representation of the address.

        Returns:
            str: The street number followed by the street name.
        """
        return f'{self.number} {self.street}'


class Letting(models.Model):
    """
    Property available for rent.

    Attributes:
        title (str): Name of the letting.
        address (Address): Address of the letting (one address per letting).
    """

    title = models.CharField(max_length=256)
    address = models.OneToOneField(Address, on_delete=models.CASCADE)

    def __str__(self):
        """
        Return a short representation of the letting.

        Returns:
            str: The title of the letting.
        """
        return self.title
