from math import *
from typing import Any

def bfunc_1_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['carid'] != var_bindings['v2']['carid']

def bfunc_2_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs(var_bindings['v1']['timestamp'] - var_bindings['v2']['timestamp']) <= 4

def bfunc_3_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['speed'] >= 60

def bfunc_3_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['speed'] >= 60

def bfunc_4_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs((degrees(atan2(sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])) * cos(radians(var_bindings['v2']['latitude'])), cos(radians(var_bindings['v1']['latitude'])) * sin(radians(var_bindings['v2']['latitude'])) - sin(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])))) - var_bindings['v1']['direction'] + 540) % 360 - 180) <= 3338775036890915/9007199254740992

def bfunc_5_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs((degrees(atan2(sin(radians(var_bindings['v1']['longitude'] - var_bindings['v2']['longitude'])) * cos(radians(var_bindings['v1']['latitude'])), cos(radians(var_bindings['v2']['latitude'])) * sin(radians(var_bindings['v1']['latitude'])) - sin(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v1']['longitude'] - var_bindings['v2']['longitude'])))) - var_bindings['v2']['direction'] + 540) % 360 - 180) <= 3338775036890915/9007199254740992

def bfunc_6_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return 6371 * 2 * asin(sqrt(pow(sin(radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) / 2), 2) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * pow(sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) / 2), 2))) >= 6877564608654203/281474976710656

