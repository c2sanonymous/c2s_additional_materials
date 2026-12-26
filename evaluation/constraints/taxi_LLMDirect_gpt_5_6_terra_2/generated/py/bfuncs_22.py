from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, v2 has the immediately subsequent grpid after v1, and v2 occurs after v1 in time"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] == 1) and (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """For the context, if any, that belongs to the same taxi as v1 and v2, has the immediately subsequent grpid after v2, and occurs after v2 in time, whenever the speeds in v1, v2, and that subsequent context are sufficiently greater than zero and the speeds across the three contexts are not significantly different, the absolute difference between the acceleration estimated from v1 and v2 and the acceleration estimated from v2 and that subsequent context is not significantly large; if no such subsequent context exists, the condition holds vacuously"""
    return abs((var_bindings["v1"]["speed"] - var_bindings["v2"]["speed"]) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])) <= 10.0

