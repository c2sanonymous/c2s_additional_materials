from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, i.e., their carid fields are equal."""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is the next record of that taxi after v1, i.e., grpid of v2 equals grpid of v1 plus 1."""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The timestamp of v2 is later than the timestamp of v1, and the difference between v2.timestamp and v1.timestamp is positive and sufficiently small."""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 5.0)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The vehicle is executing a hard positive acceleration, i.e., the value (v2.speed - v1.speed) / (v2.timestamp - v1.timestamp) is greater than a certain sufficiently high acceleration threshold."""
    return (var_bindings["v2"]["speed"] - var_bindings["v1"]["speed"]) > 10.0 * (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The absolute angular difference between the direction reported in v1 and the direction reported in v2 does not exceed a certain sufficiently small angular threshold, meaning no sharp turn is made during the hard acceleration."""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= 5.0

