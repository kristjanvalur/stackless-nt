"""Basic smoke tests for the stackless_nt package."""

import stackless_nt


def test_import():
    """The package can be imported."""
    assert stackless_nt is not None


def test_version():
    """The package exposes a version string."""
    assert isinstance(stackless_nt.__version__, str)
    assert stackless_nt.__version__
