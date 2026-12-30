"""The experimental part of :mod:`mesa.signals`.

These names can still change. The old imports of the stable names
still work, with a warning.
"""

from mesa.experimental._stable import warn_if_stable
from mesa.signals.batching import aggregate
from mesa.signals.core import computed_property
from mesa.signals.observable_collections import ObservableList
from mesa.signals.signal_types import ListSignals

__all__ = ["ListSignals", "ObservableList", "aggregate", "computed_property"]

__getattr__ = warn_if_stable(__name__, "mesa.signals")
