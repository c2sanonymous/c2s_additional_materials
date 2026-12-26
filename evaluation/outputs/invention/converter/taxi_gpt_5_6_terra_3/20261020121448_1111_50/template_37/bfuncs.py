from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 have equal carid values, v2's grpid is exactly three greater than v1's, v2's timestamp is later than v1's by a sufficiently short interval, and v2's speed is sufficiently high."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 3) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_1) and (var_bindings["v2"]["speed"] >= _N_THRESHOLD_2))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The haversine distance between the recorded positions is at least the maximum of zero and v2's speed multiplied by the elapsed time minus one half of a plausible upper bound on acceleration magnitude multiplied by the squared elapsed time minus an allowance for GPS position error. Convert speed to meters per second; measure elapsed time in seconds, acceleration in meters per second squared, and distance and the allowance in meters."""
    return ((12742000 * asin(sqrt(min(1, max(0, (pow(sin(radians((var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2)), 2) + (cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), 2)))))))) >= 0) and ((12742000 * asin(sqrt(min(1, max(0, (pow(sin(radians((var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2)), 2) + (cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), 2)))))))) >= ((var_bindings["v2"]["speed"] / 3.6) * (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])) - 0.5 * _N_THRESHOLD_3 * pow((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]), 2) - _N_THRESHOLD_4)

