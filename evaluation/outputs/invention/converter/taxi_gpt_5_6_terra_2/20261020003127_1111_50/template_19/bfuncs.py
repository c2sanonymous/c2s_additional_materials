from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 have the same carid."""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.grpid equals v1.grpid plus one, so v1 and v2 are consecutive contexts in the context sequence for that taxi."""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speeds recorded in both v1 and v2 are sufficiently high."""
    return (var_bindings["v1"]["speed"] >= _N_THRESHOLD_1) and (var_bindings["v2"]["speed"] >= _N_THRESHOLD_1)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The haversine distance between the longitude-latitude positions in v1 and v2 is sufficiently large for the initial geodesic bearing from v1 to v2 to be reliable."""
    return 6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)))) >= _N_THRESHOLD_2

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The signed circular change in direction from v1.direction to v2.direction is appreciable and lies within a moderate turning range."""
    return (abs(((var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"] + 540) % 360) - 180) >= _N_THRESHOLD_3) and (abs(((var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"] + 540) % 360) - 180) <= _N_THRESHOLD_4)

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The initial geodesic bearing from the position in v1 to the position in v2 lies within the circular angular arc swept by rotating v1.direction toward v2.direction according to their signed circular direction change, allowing a certain tolerance for GPS-position error and nonuniform turning motion."""
    return ((((((var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"] + 540) % 360) - 180) > 0) and (((((((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) + 360) % 360) - var_bindings["v1"]["direction"] + 540) % 360) - 180) >= -_N_THRESHOLD_5) and ((((((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) + 360) % 360) - var_bindings["v1"]["direction"] + 540) % 360) - 180) <= (((var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"] + 540) % 360) - 180) + _N_THRESHOLD_5)))) or ((((((var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"] + 540) % 360) - 180) < 0) and (((((((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) + 360) % 360) - var_bindings["v1"]["direction"] + 540) % 360) - 180) <= _N_THRESHOLD_5) and ((((((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) + 360) % 360) - var_bindings["v1"]["direction"] + 540) % 360) - 180) >= (((var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"] + 540) % 360) - 180) - _N_THRESHOLD_5))))

