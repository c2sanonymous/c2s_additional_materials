from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The latitude value recorded in v1 lies within the valid geodetic latitude range."""
    return (var_bindings["v1"]["latitude"] >= _N_THRESHOLD_1) and (var_bindings["v1"]["latitude"] <= _N_THRESHOLD_2)

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The longitude value recorded in v1 lies within the valid geodetic longitude range."""
    return (var_bindings["v1"]["longitude"] >= _N_THRESHOLD_3) and (var_bindings["v1"]["longitude"] <= _N_THRESHOLD_4)

