from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, v2 is the next context of v1 (v2.grpid = v1.grpid + 1), and v2.timestamp is greater than v1.timestamp."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 and v3 belong to the same taxi, v3 is the next context of v2 (v3.grpid = v2.grpid + 1), and v3.timestamp is greater than v2.timestamp."""
    return (var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"]) and ((var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1) and (var_bindings["v3"]["timestamp"] > var_bindings["v2"]["timestamp"]))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speeds of v1, v2, and v3 are all above a certain moving-speed threshold."""
    return (var_bindings["v1"]["speed"] > 10.0) and ((var_bindings["v2"]["speed"] > 10.0) and (var_bindings["v3"]["speed"] > 10.0))

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The absolute difference between the smaller angular difference of the segment bearing from v1's GPS position to v2's GPS position and the segment bearing from v2's GPS position to v3's GPS position, and the smaller angular difference between v1.direction and v3.direction, does not exceed a certain angular-consistency threshold."""
    return abs(degrees(acos(cos(radians(degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) - degrees(atan2(sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"])) * cos(radians(var_bindings["v3"]["latitude"])), cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v3"]["latitude"])) - sin(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"])))))))) - degrees(acos(cos(radians(var_bindings["v1"]["direction"] - var_bindings["v3"]["direction"]))))) <= 90.0

