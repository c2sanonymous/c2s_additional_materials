from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 have the same carid, and v2.grpid is at least 2 greater than v1.grpid."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["grpid"] >= var_bindings["v1"]["grpid"] + 2)

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v3.carid equals v1.carid, and v3.grpid equals v1.grpid plus 1."""
    return (var_bindings["v3"]["carid"] == var_bindings["v1"]["carid"]) and (var_bindings["v3"]["grpid"] == var_bindings["v1"]["grpid"] + 1)

