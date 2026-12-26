from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The latitude recorded in context v1 lies within the valid geographic range from -90 degrees to 90 degrees."""
    return (var_bindings["v1"]["latitude"] >= -90) and (var_bindings["v1"]["latitude"] <= 90)

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The longitude recorded in context v1 lies within the valid geographic range from -180 degrees to 180 degrees."""
    return (var_bindings["v1"]["longitude"] >= -180) and (var_bindings["v1"]["longitude"] <= 180)

