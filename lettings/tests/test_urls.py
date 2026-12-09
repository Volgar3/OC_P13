"""Tests of the lettings URLs."""

from django.urls import resolve, reverse

from lettings import views


def test_index_url():
    """Check that the lettings index URL is reversed and resolved correctly."""
    url = reverse('lettings:index')
    assert url == '/lettings/'
    assert resolve(url).func == views.index


def test_letting_url():
    """Check that the letting detail URL is reversed and resolved correctly."""
    url = reverse('lettings:letting', kwargs={'letting_id': 1})
    assert url == '/lettings/1/'
    assert resolve(url).func == views.letting
