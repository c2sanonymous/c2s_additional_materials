from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The direction recorded in context v1 is greater than or equal to 0 degrees and strictly less than 360 degrees."""
    return (var_bindings["v1"]["direction"] >= 0) and (var_bindings["v1"]["direction"] < 360)

