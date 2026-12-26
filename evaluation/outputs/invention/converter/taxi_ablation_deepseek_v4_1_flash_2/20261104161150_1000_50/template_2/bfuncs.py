from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi and the difference between their grpid values is between 2 and 4 inclusive"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((abs(var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"]) >= 2) and (abs(var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"]) <= 4))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp of v2 is later than the timestamp of v1 and their elapsed time is within a certain time window"""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the average speed computed from the haversine distance between v1's and v2's longitude and latitude and their elapsed time does not significantly exceed the larger of the speeds recorded in v1 and v2 by more than a certain tolerance"""
    return (6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))))) / ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / (60 * 60)) <= max(var_bindings["v1"]["speed"], var_bindings["v2"]["speed"]) + _N_THRESHOLD_2

