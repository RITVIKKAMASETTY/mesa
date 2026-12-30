"""Stable names are in their own module, and their old imports still work."""

import importlib
import warnings

import pytest

MODULES = [
    ("mesa.experimental.mesa_signals", "mesa.signals"),
    ("mesa.experimental.scenarios", "mesa.scenarios"),
    ("mesa.experimental.continuous_space", "mesa.continuous_space"),
    ("mesa.experimental.data_collection", "mesa.recording"),
]


@pytest.mark.parametrize(("old", "new"), MODULES)
def test_old_imports_warn(old, new):
    """The old import of a stable name gives the same object, with a warning."""
    old, new = importlib.import_module(old), importlib.import_module(new)
    for name in new.__all__:
        with pytest.warns(FutureWarning, match=f"Import it from {new.__name__} "):
            assert getattr(old, name) is getattr(new, name)


@pytest.mark.parametrize(("old", "new"), MODULES)
def test_names_are_stable_or_experimental(old, new):
    """No name is in both modules, and an experimental name gives no warning."""
    old, new = importlib.import_module(old), importlib.import_module(new)
    assert not set(old.__all__) & set(new.__all__)
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        for name in old.__all__:
            getattr(old, name)
    assert not hasattr(old, "missing")
