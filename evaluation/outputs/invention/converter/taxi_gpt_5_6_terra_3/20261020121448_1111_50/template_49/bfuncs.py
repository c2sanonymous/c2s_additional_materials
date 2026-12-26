from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The three contexts have the same carid, v2.grpid equals v1.grpid plus one, and v3.grpid equals v2.grpid plus one."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and (var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1)))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The timestamps are strictly increasing from v1 to v3, and the elapsed time from v1 to v3 is within a configured short-time limit."""
    return (var_bindings["v1"]["timestamp"] < var_bindings["v2"]["timestamp"]) and ((var_bindings["v2"]["timestamp"] < var_bindings["v3"]["timestamp"]) and (var_bindings["v3"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speed recorded in v2 is nonnegative."""
    return var_bindings["v2"]["speed"] >= 0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """All three positions have valid latitude and longitude values and lie within a configured area sufficiently small for a common local east-north projection."""
    return (var_bindings["v1"]["latitude"] >= -90) and ((var_bindings["v1"]["latitude"] <= 90) and ((var_bindings["v2"]["latitude"] >= -90) and ((var_bindings["v2"]["latitude"] <= 90) and ((var_bindings["v3"]["latitude"] >= -90) and ((var_bindings["v3"]["latitude"] <= 90) and ((var_bindings["v1"]["longitude"] >= -180) and ((var_bindings["v1"]["longitude"] <= 180) and ((var_bindings["v2"]["longitude"] >= -180) and ((var_bindings["v2"]["longitude"] <= 180) and ((var_bindings["v3"]["longitude"] >= -180) and ((var_bindings["v3"]["longitude"] <= 180) and ((abs(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) <= _N_THRESHOLD_2) and ((abs(var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"]) <= _N_THRESHOLD_2) and ((abs(degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])), cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]))))) <= _N_THRESHOLD_2) and (abs(degrees(atan2(sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"])), cos(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"]))))) <= _N_THRESHOLD_2)))))))))))))))

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speed in v2, converted to meters per second and multiplied by the elapsed time from v1 to v3, is no greater than the magnitude of the local east-north projected displacement from v1 to v3 plus one half of a configured plausible upper bound on acceleration magnitude multiplied by the sum of the squared elapsed times from v1 to v2 and from v2 to v3, plus a configured allowance for GPS and projection error. Times are in seconds, acceleration in meters per second squared, and displacement and allowance in meters."""
    return (var_bindings["v2"]["speed"] / 3.6) * (var_bindings["v3"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= sqrt(pow(6371000 * cos(radians(var_bindings["v1"]["latitude"])) * atan2(sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"])), cos(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"]))), 2) + pow(6371000 * radians(var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"]), 2)) + 0.5 * _N_THRESHOLD_3 * (pow(var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"], 2) + pow(var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"], 2)) + _N_THRESHOLD_4

