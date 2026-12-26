from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The geographic position specified by the longitude and latitude in v1 is within the designated SmartCity service area."""
    return (var_bindings["v1"]["latitude"] >= 22.508577) and ((var_bindings["v1"]["latitude"] <= 22.76425) and ((var_bindings["v1"]["longitude"] >= 113.79545) and (var_bindings["v1"]["longitude"] <= 114.65385)))

