"""The experimental part of :mod:`mesa.scenarios`.

These names can still change. The old imports of the stable names
still work, with a warning.
"""

from mesa.experimental._stable import warn_if_stable
from mesa.scenarios.disk_store import DiskStore
from mesa.scenarios.exceptions import ScenarioDataMissingException
from mesa.scenarios.runner import resume_scenarios

__all__ = ["DiskStore", "ScenarioDataMissingException", "resume_scenarios"]

__getattr__ = warn_if_stable(__name__, "mesa.scenarios")
