"""Tests of the oc_lettings_site package: custom error pages."""

import pytest
from django.test import RequestFactory
from django.views.defaults import server_error
from pytest_django.asserts import assertTemplateUsed


def test_dummy():
    """Placeholder test kept from the original project."""
    assert 1


@pytest.mark.django_db
def test_unknown_url_returns_404(client):
    """
    Check that an unknown URL returns the custom 404 page.

    Parameters:
        client (Client): Django test client provided by pytest-django.
    """
    response = client.get('/this-page-does-not-exist/')
    assert response.status_code == 404
    assertTemplateUsed(response, '404.html')


def test_500_page_uses_custom_template():
    """Check that the server error view renders the custom 500 page."""
    request = RequestFactory().get('/')
    response = server_error(request)
    assert response.status_code == 500
    assert b'500 - Server error' in response.content
