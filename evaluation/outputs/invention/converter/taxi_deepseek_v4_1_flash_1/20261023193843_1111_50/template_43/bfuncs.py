from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the id recorded in v1 is greater than zero"""
    return var_bindings["v1"]["id"] > 0

