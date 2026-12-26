from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 have the same carid (belong to the same taxi)."""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is the immediate successor of v1 in the same taxi (v2.grpid = v1.grpid + 1)."""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is greater than v1.timestamp."""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.speed is above a certain high-speed threshold."""
    return var_bindings["v1"]["speed"] > 60.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.speed is below a certain near-zero speed threshold."""
    return var_bindings["v2"]["speed"] < 5.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the GPS speed from v1 to v2, computed as the haversine distance between the GPS positions of v1 and v2 divided by (v2.timestamp - v1.timestamp), does not exceed v1.speed after unit conversion."""
    return (6371.0 * 2 * atan2(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2)), sqrt(1 - (pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2))))) / ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / 3600) <= var_bindings["v1"]["speed"]

