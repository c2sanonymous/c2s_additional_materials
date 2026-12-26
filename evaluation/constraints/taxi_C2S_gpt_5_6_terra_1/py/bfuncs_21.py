from math import *
from typing import Any

def bfunc_1_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['carid'] != var_bindings['v2']['carid']

def bfunc_2_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs(var_bindings['v1']['timestamp'] - var_bindings['v2']['timestamp']) <= 42

def bfunc_3_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['speed'] >= 29

def bfunc_3_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['speed'] >= 29

def bfunc_4_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return 6371 * 2 * asin(sqrt(pow(sin((radians(var_bindings['v1']['latitude']) - radians(var_bindings['v2']['latitude'])) / 2), 2) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * pow(sin((radians(var_bindings['v1']['longitude']) - radians(var_bindings['v2']['longitude'])) / 2), 2))) <= 5847159368895065/36028797018963968

def bfunc_5_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return min(abs(var_bindings['v1']['direction'] - var_bindings['v2']['direction']), 360 - abs(var_bindings['v1']['direction'] - var_bindings['v2']['direction'])) <= 0

def bfunc_6_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return min(abs(var_bindings['v2']['direction'] - (degrees(atan2(sin(radians(var_bindings['v1']['longitude'] - var_bindings['v2']['longitude'])) * cos(radians(var_bindings['v1']['latitude'])), cos(radians(var_bindings['v2']['latitude'])) * sin(radians(var_bindings['v1']['latitude'])) - sin(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v1']['longitude'] - var_bindings['v2']['longitude'])))) + 360) % 360), 360 - abs(var_bindings['v2']['direction'] - (degrees(atan2(sin(radians(var_bindings['v1']['longitude'] - var_bindings['v2']['longitude'])) * cos(radians(var_bindings['v1']['latitude'])), cos(radians(var_bindings['v2']['latitude'])) * sin(radians(var_bindings['v1']['latitude'])) - sin(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v1']['longitude'] - var_bindings['v2']['longitude'])))) + 360) % 360)) <= 7996569925835363/281474976710656

def bfunc_7_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['speed'] <= var_bindings['v1']['speed'] + 15

