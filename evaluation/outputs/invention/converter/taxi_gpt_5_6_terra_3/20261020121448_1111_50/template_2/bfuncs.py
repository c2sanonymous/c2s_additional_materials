from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The latitude recorded in v1 is between -90 and 90 degrees inclusive."""
    return (var_bindings["v1"]["latitude"] >= -90) and (var_bindings["v1"]["latitude"] <= 90)

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The longitude recorded in v1 is between -180 and 180 degrees inclusive."""
    return (var_bindings["v1"]["longitude"] >= -180) and (var_bindings["v1"]["longitude"] <= 180)

