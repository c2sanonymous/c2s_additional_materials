from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The latitude recorded in context v1 is between -90 and 90 degrees, and the longitude recorded in context v1 is between -180 and 180 degrees."""
    return (var_bindings["v1"]["latitude"] >= -90) and ((var_bindings["v1"]["latitude"] <= 90) and ((var_bindings["v1"]["longitude"] >= -180) and (var_bindings["v1"]["longitude"] <= 180)))

