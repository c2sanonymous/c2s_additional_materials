from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The longitude recorded in context v1 lies within the valid geographic longitude range, and the latitude recorded in context v1 lies within the valid geographic latitude range."""
    return (var_bindings["v1"]["longitude"] >= -180) and ((var_bindings["v1"]["longitude"] <= 180) and ((var_bindings["v1"]["latitude"] >= -90) and (var_bindings["v1"]["latitude"] <= 90)))

