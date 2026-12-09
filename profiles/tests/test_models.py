"""Tests of the profiles models."""


def test_profile_str(profile):
    """Check that a profile is displayed as the username of its user."""
    assert str(profile) == 'johndoe'
