from math import *
from typing import Any

def bfunc_1_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['carid'] == var_bindings['v2']['carid']

def bfunc_1_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['grpid'] >= var_bindings['v1']['grpid'] + 2

def bfunc_1_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['grpid'] <= var_bindings['v1']['grpid'] + 4

def bfunc_1_c4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return min(abs(var_bindings['v1']['direction'] - var_bindings['v2']['direction']), 360 - abs(var_bindings['v1']['direction'] - var_bindings['v2']['direction'])) <= 3896960758367221/18014398509481984

def bfunc_1_c5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['speed'] >= 107

def bfunc_1_c6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['speed'] >= 94

def bfunc_2_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs(6371 * (2 * atan2(sqrt(pow(sin(radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) / 2), 2) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * pow(sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) / 2), 2)), sqrt(1 - (pow(sin(radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) / 2), 2) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * pow(sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) / 2), 2))))) - (var_bindings['v1']['speed'] + var_bindings['v2']['speed']) / 2 * ((var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp']) / 3600)) <= 3896960758367221/18014398509481984

