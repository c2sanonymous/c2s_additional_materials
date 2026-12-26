from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi and v2's grpid is less than v1's grpid"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["grpid"] < var_bindings["v1"]["grpid"])

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v3 belong to the same taxi and v3's grpid equals v1's grpid minus one"""
    return (var_bindings["v1"]["carid"] == var_bindings["v3"]["carid"]) and (var_bindings["v3"]["grpid"] == var_bindings["v1"]["grpid"] - 1)

