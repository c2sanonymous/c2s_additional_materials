from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 belong to the same taxi, i.e., v1.carid = v2.carid and v2.carid = v3.carid."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"])

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is the immediate successor of v1 for that taxi, i.e., v2.grpid = v1.grpid + 1."""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v3 is the immediate successor of v2 for that taxi, i.e., v3.grpid = v2.grpid + 1."""
    return var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The timestamps are strictly increasing, i.e., v1.timestamp < v2.timestamp and v2.timestamp < v3.timestamp."""
    return (var_bindings["v1"]["timestamp"] < var_bindings["v2"]["timestamp"]) and (var_bindings["v2"]["timestamp"] < var_bindings["v3"]["timestamp"])

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speeds of v1, v2, and v3 are all above a certain moving-speed threshold."""
    return (var_bindings["v1"]["speed"] > 10.0) and ((var_bindings["v2"]["speed"] > 10.0) and (var_bindings["v3"]["speed"] > 10.0))

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The haversine distances between the GPS positions of v1 and v2 and between the GPS positions of v2 and v3 are both greater than zero."""
    return (6371.0 * 2 * asin(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2))) > 0) and (6371.0 * 2 * asin(sqrt(pow(sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * pow(sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"]) / 2), 2))) > 0)

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The smaller angular difference between the bearing from v1's GPS position to v2's GPS position and the bearing from v2's GPS position to v3's GPS position, divided by the sum of these two haversine distances, does not exceed a certain maximum drivable curvature threshold."""
    return acos(cos(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]))) - atan2(sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"])) * cos(radians(var_bindings["v3"]["latitude"])), cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v3"]["latitude"])) - sin(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"]))))) / (6371.0 * 2 * asin(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2))) + 6371.0 * 2 * asin(sqrt(pow(sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * pow(sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"]) / 2), 2)))) <= 250.0

