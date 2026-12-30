"""Keep the old imports of names that have become stable."""

import importlib
import warnings


def warn_if_stable(old: str, new: str):
    """Return a ``__getattr__`` for module ``old`` that finds the names of ``new``."""

    def __getattr__(name):  # noqa: N807
        module = importlib.import_module(new)
        if name not in module.__all__:
            raise AttributeError(f"module {old!r} has no attribute {name!r}")
        warnings.warn(
            f"{name} is stable now. Import it from {new} instead of {old}.",
            FutureWarning,
            stacklevel=2,
        )
        return getattr(module, name)

    return __getattr__
