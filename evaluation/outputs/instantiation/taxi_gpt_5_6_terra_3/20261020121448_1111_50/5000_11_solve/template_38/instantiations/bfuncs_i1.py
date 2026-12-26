from math import *
from typing import Any

def bfunc_1_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['carid'] == var_bindings['v2']['carid']

def bfunc_1_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['grpid'] == var_bindings['v1']['grpid'] + 3

def bfunc_1_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] > var_bindings['v1']['timestamp']

def bfunc_1_c4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp'] <= 10

def bfunc_1_c5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['speed'] >= 0

def bfunc_1_c6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['speed'] >= 0

def bfunc_2_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return (var_bindings['v2']['speed'] - var_bindings['v1']['speed']) / 3.6 <= 8029673752271415/18014398509481984 * (var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp'])

def bfunc_3_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return (var_bindings['v1']['speed'] - var_bindings['v2']['speed']) / 3.6 <= 7005599422355705/18014398509481984 * (var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp'])

