from math import *
from typing import Any

def bfunc_1_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['carid'] == var_bindings['v2']['carid']

def bfunc_1_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['grpid'] == var_bindings['v1']['grpid'] + 1

def bfunc_2_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] > var_bindings['v1']['timestamp']

def bfunc_2_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp'] <= 21

def bfunc_2_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['speed'] >= 819658195034500851/9007199254740992

def bfunc_2_c4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['speed'] >= 819658195034500851/9007199254740992

def bfunc_3_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return sqrt(pow(var_bindings['v2']['speed'] * sin(radians(var_bindings['v2']['direction'])) - var_bindings['v1']['speed'] * sin(radians(var_bindings['v1']['direction'])), 2) + pow(var_bindings['v2']['speed'] * cos(radians(var_bindings['v2']['direction'])) - var_bindings['v1']['speed'] * cos(radians(var_bindings['v1']['direction'])), 2)) / (var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp']) <= 5424790462288825/4503599627370496

