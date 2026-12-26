from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The longitude value of context v1 lies within the physically valid geographic range for Earth coordinates."""
    return (var_bindings["v1"]["longitude"] >= -180.0) and (var_bindings["v1"]["longitude"] <= 180.0)

