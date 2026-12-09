"""Shared fixtures for the lettings app tests."""

import pytest

from lettings.models import Address, Letting


@pytest.fixture
def address(db):
    """
    Create an address in the test database.

    Parameters:
        db: pytest-django fixture giving access to the test database.

    Returns:
        Address: The created address.
    """
    return Address.objects.create(
        number=42,
        street='Main Street',
        city='Springfield',
        state='CA',
        zip_code=90210,
        country_iso_code='USA',
    )


@pytest.fixture
def letting(address):
    """
    Create a letting linked to the address fixture.

    Parameters:
        address (Address): The address fixture.

    Returns:
        Letting: The created letting.
    """
    return Letting.objects.create(title='Cozy Beach House', address=address)
