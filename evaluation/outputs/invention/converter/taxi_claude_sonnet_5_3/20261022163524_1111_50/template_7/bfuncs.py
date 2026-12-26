from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The carid recorded in v1 is a non-empty string."""
    return var_bindings["v1"]["carid"] != 'STHRESHOLD1'

