from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1's GPS position (longitude and latitude) lies within the city boundary"""
    return (var_bindings["v1"]["latitude"] >= 22.50502) and ((var_bindings["v1"]["latitude"] <= 22.76425) and ((var_bindings["v1"]["longitude"] >= 113.79545) and (var_bindings["v1"]["longitude"] <= 114.65385)))

