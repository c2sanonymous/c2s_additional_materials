from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 belong to the same taxi and are consecutive contexts of that taxi in the order recorded (v2 immediately follows v1, and v3 immediately follows v2)."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and (var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1)))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is later than v1.timestamp, v3.timestamp is later than v2.timestamp, and the total elapsed time from v1.timestamp to v3.timestamp is greater than a certain stationary-check duration."""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and ((var_bindings["v3"]["timestamp"] > var_bindings["v2"]["timestamp"]) and (var_bindings["v3"]["timestamp"] - var_bindings["v1"]["timestamp"] > 2.0))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the GPS locations (longitude and latitude) recorded in v1 and v2 is below a certain small stationary radius, and the haversine distance between the GPS locations recorded in v2 and v3 is also below that same small stationary radius."""
    return (2 * 6371.0 * asin(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))) <= 0.005) and (2 * 6371.0 * asin(sqrt(sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"]) / 2) * sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"]) / 2) + cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"]) / 2) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"]) / 2))) <= 0.005)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute angular difference between the direction recorded in v1 and the direction recorded in v3 does not exceed a certain small angular threshold."""
    return abs(((var_bindings["v1"]["direction"] - var_bindings["v3"]["direction"] + 540) % 360) - 180) <= 5.0

