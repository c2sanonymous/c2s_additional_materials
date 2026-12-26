from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The latitude recorded in v1 is exactly zero and the longitude recorded in v1 is exactly zero."""
    return (var_bindings["v1"]["latitude"] == 0) and (var_bindings["v1"]["longitude"] == 0)

