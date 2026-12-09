"""Shared fixtures for the profiles app tests."""

import pytest
from django.contrib.auth.models import User

from profiles.models import Profile


@pytest.fixture
def profile(db):
    """
    Create a user and its profile in the test database.

    Parameters:
        db: pytest-django fixture giving access to the test database.

    Returns:
        Profile: The created profile.
    """
    user = User.objects.create_user(
        username='johndoe',
        password='Test1234!',
        first_name='John',
        last_name='Doe',
        email='john.doe@example.com',
    )
    return Profile.objects.create(user=user, favorite_city='Boston')
