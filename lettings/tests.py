"""Tests of the lettings app."""

import pytest
from pytest_django.asserts import assertTemplateUsed


@pytest.mark.django_db
def test_unknown_letting_returns_404(client):
    """
    Check that requesting a letting that does not exist returns the custom 404 page.

    Parameters:
        client (Client): Django test client provided by pytest-django.
    """
    response = client.get('/lettings/999/')
    assert response.status_code == 404
    assertTemplateUsed(response, '404.html')
