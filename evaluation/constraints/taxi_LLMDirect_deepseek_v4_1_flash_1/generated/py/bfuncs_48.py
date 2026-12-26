from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The geographic distance from the position recorded by the longitude and latitude in v1 to the fixed central reference point of the city is less than the central-region radius."""
    return (var_bindings["v1"]["longitude"] >= 114.0579 - 0.05) and ((var_bindings["v1"]["longitude"] <= 114.0579 + 0.05) and ((var_bindings["v1"]["latitude"] >= 22.5431 - 0.05) and (var_bindings["v1"]["latitude"] <= 22.5431 + 0.05)))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speed recorded in v1 does not exceed the central-area speed threshold, which is lower than the speed threshold applicable outside the central region."""
    return var_bindings["v1"]["speed"] <= 100.0

