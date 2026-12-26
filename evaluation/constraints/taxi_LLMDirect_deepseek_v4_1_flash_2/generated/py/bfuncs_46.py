from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi."""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The timestamp recorded in v2 is later than the timestamp recorded in v1."""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The time difference v2.timestamp - v1.timestamp is within a certain short time window."""
    return var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 60.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.speed is above a certain moving-speed threshold."""
    return var_bindings["v1"]["speed"] > 5.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.speed is above the same moving-speed threshold."""
    return var_bindings["v2"]["speed"] > 5.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """There exists at least one context v3 of the same taxi with grpid strictly between v1.grpid and v2.grpid."""
    return var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] >= 2

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """Every context v3 of the same taxi with grpid strictly between v1.grpid and v2.grpid also has speed above the same moving-speed threshold."""
    return (var_bindings["v1"]["speed"] > 5.0) and (var_bindings["v2"]["speed"] > 5.0)

def bfunc_8(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The smaller angular difference between the direction recorded in v1 and the direction recorded in v2 does not exceed a certain maximum cumulative heading-change threshold plausible for a moving taxi over such a short time window."""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= 90.0

