from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The geographic position determined by the longitude and latitude recorded in v1 lies within a certain city boundary."""
    return (var_bindings["v1"]["latitude"] >= 22.50502) and ((var_bindings["v1"]["latitude"] <= 22.76425) and ((var_bindings["v1"]["longitude"] >= 113.796776) and (var_bindings["v1"]["longitude"] <= 114.65385)))

