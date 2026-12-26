from math import *
from typing import Any

def bfunc_1_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['carid'] != var_bindings['v2']['carid']

def bfunc_2_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs(var_bindings['v1']['timestamp'] - var_bindings['v2']['timestamp']) <= 7

def bfunc_3_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return pow(abs(var_bindings['v1']['latitude'] - var_bindings['v2']['latitude']), 2) + pow(abs(var_bindings['v1']['longitude'] - var_bindings['v2']['longitude']), 2) <= 4835703278458517/1208925819614629174706176

def bfunc_4_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return min(abs(var_bindings['v1']['direction'] - var_bindings['v2']['direction']), 360 - abs(var_bindings['v1']['direction'] - var_bindings['v2']['direction'])) <= 0

def bfunc_5_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs((var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) * cos(radians(var_bindings['v1']['direction'])) + (var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) * cos(radians(var_bindings['v1']['latitude'])) * sin(radians(var_bindings['v1']['direction']))) <= 6405447412154905/147573952589676412928

def bfunc_6_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['speed'] > 16999999/1000000

def bfunc_6_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['speed'] > 16999999/1000000

def bfunc_7_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs(var_bindings['v1']['speed'] - var_bindings['v2']['speed']) > 15

