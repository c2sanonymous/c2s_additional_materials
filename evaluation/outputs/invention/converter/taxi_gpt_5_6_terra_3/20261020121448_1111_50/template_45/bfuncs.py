from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The three contexts have equal carid values, v2.grpid equals v1.grpid plus one, and v3.grpid equals v2.grpid plus one."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and (var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1)))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The timestamps are strictly increasing from v1 to v2 to v3, and the elapsed time from v1 to v3 is within a configured sufficiently short interval."""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and ((var_bindings["v3"]["timestamp"] > var_bindings["v2"]["timestamp"]) and ((var_bindings["v3"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_1))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speed recorded in v1 is nonnegative."""
    return var_bindings["v1"]["speed"] >= 0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """Each of the three contexts has a latitude between -90 and 90 degrees inclusive and a longitude between -180 and 180 degrees inclusive."""
    return (var_bindings["v1"]["latitude"] >= -90) and ((var_bindings["v1"]["latitude"] <= 90) and ((var_bindings["v1"]["longitude"] >= -180) and ((var_bindings["v1"]["longitude"] <= 180) and ((var_bindings["v2"]["latitude"] >= -90) and ((var_bindings["v2"]["latitude"] <= 90) and ((var_bindings["v2"]["longitude"] >= -180) and ((var_bindings["v2"]["longitude"] <= 180) and ((var_bindings["v3"]["latitude"] >= -90) and ((var_bindings["v3"]["latitude"] <= 90) and ((var_bindings["v3"]["longitude"] >= -180) and (var_bindings["v3"]["longitude"] <= 180)))))))))))

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The sum of the haversine distances from v1 to v2 and from v2 to v3 is at most the speed in v1, converted to meters per second, multiplied by the elapsed time from v1 to v3, plus one half of a configured plausible acceleration upper bound multiplied by the square of that elapsed time, plus a configured GPS position error allowance for the three readings. Elapsed time is in seconds, acceleration in meters per second squared, and distances and allowance in meters."""
    return (12742000 * asin(sqrt(min(1, max(0, pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + (cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2))))))) + (12742000 * asin(sqrt(min(1, max(0, pow(sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"]) / 2), 2) + (cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * pow(sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"]) / 2), 2))))))) <= ((var_bindings["v1"]["speed"] / 3.6) * (var_bindings["v3"]["timestamp"] - var_bindings["v1"]["timestamp"])) + 0.5 * _N_THRESHOLD_2 * pow(var_bindings["v3"]["timestamp"] - var_bindings["v1"]["timestamp"], 2) + _N_THRESHOLD_3

