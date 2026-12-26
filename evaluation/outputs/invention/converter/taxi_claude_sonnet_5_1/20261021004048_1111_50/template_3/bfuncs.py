from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The latitude recorded in v1 is greater than or equal to -90 degrees and less than or equal to 90 degrees."""
    return (var_bindings["v1"]["latitude"] >= -90) and (var_bindings["v1"]["latitude"] <= 90)

