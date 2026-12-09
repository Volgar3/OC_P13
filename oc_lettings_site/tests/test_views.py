"""Tests of the home page and of the custom error pages."""

import pytest
from django.test import RequestFactory
from django.urls import reverse
from django.views.defaults import server_error
from pytest_django.asserts import assertContains, assertTemplateUsed


def test_index_view(client):
    """
    Check that the home page is displayed with its template.

    Parameters:
        client (Client): Django test client provided by pytest-django.
    """
    response = client.get(reverse('index'))
    assert response.status_code == 200
    assertTemplateUsed(response, 'index.html')
    assertContains(response, 'Welcome to Holiday Homes')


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
