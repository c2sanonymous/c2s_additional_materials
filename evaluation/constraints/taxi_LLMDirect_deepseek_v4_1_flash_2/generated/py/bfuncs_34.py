from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are contexts of the same taxi (v1.carid = v2.carid)."""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is the immediate successor of v1 in that taxi's context sequence (v2.grpid = v1.grpid + 1)."""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 occurs later than v1 (v2.timestamp > v1.timestamp)."""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1's speed is below a near-zero speed threshold."""
    return var_bindings["v1"]["speed"] < 2.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2's speed is above a moving-speed threshold."""
    return var_bindings["v2"]["speed"] > 5.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The haversine distance between the GPS positions in v1 and v2 divided by (v2.timestamp - v1.timestamp) is above a minimum positive average speed threshold."""
    return (2 * 6371.0 * asin(sqrt(sin(radians((var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2)) * sin(radians((var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2)) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)) * sin(radians((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))))) / ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / (60 * 60)) > 1.0

