"""The experimental part of :mod:`mesa.continuous_space`.

Everything in this module is stable now. The old imports of the stable names
still work, with a warning.
"""

from mesa.experimental._stable import warn_if_stable

__all__ = []

__getattr__ = warn_if_stable(__name__, "mesa.continuous_space")
