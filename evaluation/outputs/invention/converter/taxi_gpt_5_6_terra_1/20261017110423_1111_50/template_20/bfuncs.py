from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The carid recorded in v1 equals the carid recorded in v2."""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The grpid recorded in v2 is exactly one greater than the grpid recorded in v1, so v1 and v2 are consecutive contexts for the same taxi."""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The timestamp difference between v2 and v1 is within a relatively short reporting interval."""
    return var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """Exactly one of the speeds recorded in v1 and v2 is sufficiently high and the other is sufficiently low."""
    return (((var_bindings["v1"]["speed"] >= _N_THRESHOLD_2) and (var_bindings["v2"]["speed"] <= _N_THRESHOLD_3))) or (((var_bindings["v2"]["speed"] >= _N_THRESHOLD_2) and (var_bindings["v1"]["speed"] <= _N_THRESHOLD_3)))

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The geographic displacement from the longitude and latitude of v1 to those of v2 is not significantly lower than a conservative distance expected from the average of the speeds recorded in v1 and v2 multiplied by the timestamp difference between v2 and v1."""
    return (6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))))) >= _N_THRESHOLD_4 * ((var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2) * ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / (60 * 60))

