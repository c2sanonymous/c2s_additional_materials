from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 have the same carid, v2.grpid equals v1.grpid plus three, v2.timestamp is later than v1.timestamp by a sufficiently short interval, and both recorded speeds are nonnegative."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 3) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_1) and ((var_bindings["v1"]["speed"] >= 0) and (var_bindings["v2"]["speed"] >= 0)))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The haversine distance between the recorded positions is at most the average of the two recorded speeds multiplied by elapsed time, plus one quarter of a plausible upper bound on the magnitude of the taxi's speed-change rate multiplied by the square of elapsed time, plus an allowance for GPS position error. Convert speeds to meters per second; use seconds for elapsed time, meters per second squared for the speed-change bound, and meters for distance and the error allowance."""
    return (2 * 6371000 * asin(sqrt(min(1, max(0, (pow(sin(radians((var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2)), 2) + (cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), 2)))))))) <= (((var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 7.2) * (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])) + 0.25 * _N_THRESHOLD_2 * pow((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]), 2) + _N_THRESHOLD_3

