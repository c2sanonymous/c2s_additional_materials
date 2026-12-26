from math import *
from typing import Any

def bfunc_1_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['carid'] == var_bindings['v2']['carid']

def bfunc_1_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['carid'] == var_bindings['v3']['carid']

def bfunc_1_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['grpid'] == var_bindings['v1']['grpid'] + 1

def bfunc_1_c4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['grpid'] == var_bindings['v2']['grpid'] + 1

def bfunc_1_c5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] > var_bindings['v1']['timestamp']

def bfunc_1_c6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['timestamp'] > var_bindings['v2']['timestamp']

def bfunc_1_c7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['timestamp'] - var_bindings['v1']['timestamp'] <= _N_THRESHOLD_1

def bfunc_2_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs((var_bindings['v3']['speed'] - var_bindings['v2']['speed']) / (var_bindings['v3']['timestamp'] - var_bindings['v2']['timestamp']) - (var_bindings['v2']['speed'] - var_bindings['v1']['speed']) / (var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp'])) / ((var_bindings['v3']['timestamp'] - var_bindings['v2']['timestamp'] + (var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp'])) / 2) <= _N_THRESHOLD_2

