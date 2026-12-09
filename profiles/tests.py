"""Tests of the profiles app."""

import pytest
from pytest_django.asserts import assertTemplateUsed


@pytest.mark.django_db
def test_unknown_profile_returns_404(client):
    """
    Check that requesting a profile that does not exist returns the custom 404 page.

    Parameters:
        client (Client): Django test client provided by pytest-django.
    """
    response = client.get('/profiles/unknown-user/')
    assert response.status_code == 404
    assertTemplateUsed(response, '404.html')
