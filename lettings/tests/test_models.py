"""Tests of the lettings models."""

from lettings.models import Address


def test_address_str(address):
    """Check that an address is displayed as its number followed by its street."""
    assert str(address) == '42 Main Street'


def test_address_verbose_name_plural():
    """Check that the plural name of Address is "addresses" (and not "addresss")."""
    assert Address._meta.verbose_name_plural == 'addresses'


def test_letting_str(letting):
    """Check that a letting is displayed as its title."""
    assert str(letting) == 'Cozy Beach House'
