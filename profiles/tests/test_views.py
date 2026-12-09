"""Tests of the profiles views."""

import pytest
from django.urls import reverse
from pytest_django.asserts import assertContains, assertTemplateUsed


def test_index_view_lists_profiles(client, profile):
    """
    Check that the index page displays the existing profiles.

    Parameters:
        client (Client): Django test client provided by pytest-django.
        profile (Profile): The profile fixture.
    """
    response = client.get(reverse('profiles:index'))
    assert response.status_code == 200
    assertTemplateUsed(response, 'profiles/index.html')
    assertContains(response, 'johndoe')


@pytest.mark.django_db
def test_index_view_without_profiles(client):
    """
    Check that the index page is displayed even when there is no profile.

    Parameters:
        client (Client): Django test client provided by pytest-django.
    """
    response = client.get(reverse('profiles:index'))
    assert response.status_code == 200
    assertTemplateUsed(response, 'profiles/index.html')


def test_profile_view(client, profile):
    """
    Check that the detail page displays the user's information.

    Parameters:
        client (Client): Django test client provided by pytest-django.
        profile (Profile): The profile fixture.
    """
    response = client.get(reverse('profiles:profile', kwargs={'username': 'johndoe'}))
    assert response.status_code == 200
    assertTemplateUsed(response, 'profiles/profile.html')
    assertContains(response, 'johndoe')
    assertContains(response, 'John')
    assertContains(response, 'john.doe@example.com')
    assertContains(response, 'Boston')


@pytest.mark.django_db
def test_unknown_profile_returns_404(client):
    """
    Check that requesting a profile that does not exist returns the custom 404 page.

    Parameters:
        client (Client): Django test client provided by pytest-django.
    """
    response = client.get(reverse('profiles:profile', kwargs={'username': 'unknown-user'}))
    assert response.status_code == 404
    assertTemplateUsed(response, '404.html')
