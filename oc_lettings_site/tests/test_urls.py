"""Tests of the root URLs."""

from django.urls import resolve, reverse

from oc_lettings_site import views


def test_index_url():
    """Check that the home page URL is reversed and resolved correctly."""
    url = reverse('index')
    assert url == '/'
    assert resolve(url).func == views.index
