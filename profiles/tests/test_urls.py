"""Tests of the profiles URLs."""

from django.urls import resolve, reverse

from profiles import views


def test_index_url():
    """Check that the profiles index URL is reversed and resolved correctly."""
    url = reverse('profiles:index')
    assert url == '/profiles/'
    assert resolve(url).func == views.index


def test_profile_url():
    """Check that the profile detail URL is reversed and resolved correctly."""
    url = reverse('profiles:profile', kwargs={'username': 'johndoe'})
    assert url == '/profiles/johndoe/'
    assert resolve(url).func == views.profile
