from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 have the same carid, and the grpid of v2 is exactly three greater than that of v1."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 3)

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The timestamp of v2 is later than that of v1 by a sufficiently short interval."""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speed in v1 is nonnegative, and its direction is at least 0 degrees and less than 360 degrees."""
    return (var_bindings["v1"]["speed"] >= 0) and ((var_bindings["v1"]["direction"] >= 0) and (var_bindings["v1"]["direction"] < 360))

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The positions recorded in v1 and v2 are sufficiently close for a local east-north projection."""
    return sqrt(pow(6371000 * cos(radians((var_bindings["v1"]["latitude"] + var_bindings["v2"]["latitude"]) / 2)) * atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])), cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]))), 2) + pow(6371000 * radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]), 2)) <= _N_THRESHOLD_2

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The magnitude of the difference between the observed displacement from v1 to v2 and the displacement predicted by v1's initial velocity multiplied by elapsed time does not exceed one half of a plausible upper bound on acceleration magnitude multiplied by the squared elapsed time, plus an allowance for GPS and local projection error. Compute observed displacement from the recorded latitudes and longitudes in a common local east-north plane, and compute initial velocity from v1's speed and direction, converting speed to meters per second and interpreting direction clockwise from true north. Measure elapsed time in seconds, acceleration in meters per second squared, and displacement and the error allowance in meters."""
    return sqrt(pow((6371000 * cos(radians((var_bindings["v1"]["latitude"] + var_bindings["v2"]["latitude"]) / 2)) * atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])), cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) - ((var_bindings["v1"]["speed"] / 3.6) * sin(radians(var_bindings["v1"]["direction"])) * (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])), 2) + pow((6371000 * radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"])) - ((var_bindings["v1"]["speed"] / 3.6) * cos(radians(var_bindings["v1"]["direction"])) * (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])), 2)) <= 0.5 * _N_THRESHOLD_3 * pow(var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"], 2) + _N_THRESHOLD_4

