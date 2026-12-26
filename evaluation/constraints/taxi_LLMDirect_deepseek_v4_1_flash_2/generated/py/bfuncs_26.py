from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 belong to the same taxi, with v2.grpid = v1.grpid + 1 and v3.grpid = v2.grpid + 1; v1.timestamp < v2.timestamp and v2.timestamp < v3.timestamp; v3.timestamp - v1.timestamp is less than a certain small stationary-observation duration; and v1.speed, v2.speed, and v3.speed are all below a certain near-zero speed threshold."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and ((var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and ((var_bindings["v3"]["timestamp"] > var_bindings["v2"]["timestamp"]) and ((var_bindings["v3"]["timestamp"] - var_bindings["v1"]["timestamp"] < 70.0) and ((var_bindings["v1"]["speed"] < 2.0) and ((var_bindings["v2"]["speed"] < 2.0) and (var_bindings["v3"]["speed"] < 2.0)))))))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the smaller angular difference between v1.direction and v3.direction does not exceed a certain maximum heading-drift threshold."""
    return abs((var_bindings["v1"]["direction"] - var_bindings["v3"]["direction"] + 180) % 360 - 180) <= 90.0

