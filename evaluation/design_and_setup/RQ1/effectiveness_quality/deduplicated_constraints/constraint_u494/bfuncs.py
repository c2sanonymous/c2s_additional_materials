from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speed recorded in v1 does not exceed a certain maximum plausible speed for a taxi operating in the city."""
    return var_bindings["v1"]["speed"] <= 114.0

