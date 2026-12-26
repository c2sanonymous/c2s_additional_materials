from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi and v2 is the immediate successor of v1 (i.e., v2.grpid = v1.grpid + 1)."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["grpid"] == (var_bindings["v1"]["grpid"] + 1))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The timestamp of v2 is later than the timestamp of v1, so the time difference between v2.timestamp and v1.timestamp is positive."""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The time difference between v2.timestamp and v1.timestamp is within a maximum allowed reporting interval."""
    return (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 65.0

