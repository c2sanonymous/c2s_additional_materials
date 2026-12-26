from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The latitude recorded in v1 lies within a valid and reasonable range for geographic latitude."""
    return (var_bindings["v1"]["latitude"] >= _N_THRESHOLD_1) and (var_bindings["v1"]["latitude"] <= _N_THRESHOLD_2)

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The longitude recorded in v1 lies within a valid and reasonable range for geographic longitude."""
    return (var_bindings["v1"]["longitude"] >= _N_THRESHOLD_3) and (var_bindings["v1"]["longitude"] <= _N_THRESHOLD_4)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The latitude recorded in v1 is sufficiently close to zero and the longitude recorded in v1 is sufficiently close to zero."""
    return (abs(var_bindings["v1"]["latitude"]) < _N_THRESHOLD_5) and (abs(var_bindings["v1"]["longitude"]) < _N_THRESHOLD_6)

