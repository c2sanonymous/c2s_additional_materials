from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 have different carid values."""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The timestamp of v2 is later than that of v1 by a sufficiently short interval."""
    return ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"])) and (((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_1))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The haversine distance between the positions recorded in v1 and v2 is at least a conservative minimum horizontal separation minus a plausible upper bound on taxi travel speed multiplied by the elapsed time from v1 to v2, minus an allowance for GPS position error. Distances and the allowance are measured in meters, elapsed time in seconds, and the speed bound in meters per second."""
    return 12742000 * asin(sqrt(min(1, max(0, pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2))))) >= _N_THRESHOLD_2 - _N_THRESHOLD_3 * (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) - _N_THRESHOLD_4

