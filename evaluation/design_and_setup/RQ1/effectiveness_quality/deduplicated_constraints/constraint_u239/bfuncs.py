from math import *
from typing import Any

def bfunc_1_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['carid'] != var_bindings['v2']['carid']

def bfunc_2_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs(var_bindings['v1']['timestamp'] - var_bindings['v2']['timestamp']) <= 29

def bfunc_3_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return 6371 * 2 * asin(sqrt(pow(sin(radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) / 2), 2) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * pow(sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) / 2), 2))) >= 1/5

def bfunc_4_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['speed'] >= 40

def bfunc_4_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['speed'] >= 40

def bfunc_5_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['speed'] - var_bindings['v2']['speed'] >= 12

def bfunc_6_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs((degrees(atan2(sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])) * cos(radians(var_bindings['v2']['latitude'])), cos(radians(var_bindings['v1']['latitude'])) * sin(radians(var_bindings['v2']['latitude'])) - sin(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])))) - var_bindings['v1']['direction'] + 180) % 360 - 180) <= 5607528991395171/281474976710656

def bfunc_6_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs((degrees(atan2(sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])) * cos(radians(var_bindings['v2']['latitude'])), cos(radians(var_bindings['v1']['latitude'])) * sin(radians(var_bindings['v2']['latitude'])) - sin(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])))) - var_bindings['v2']['direction'] + 180) % 360 - 180) <= 5607528991395171/281474976710656

def bfunc_7_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return 6371 * 2 * asin(sqrt(pow(sin(radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) / 2), 2) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * pow(sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) / 2), 2))) / (var_bindings['v1']['speed'] - var_bindings['v2']['speed']) >= 1509235570542889/72057594037927936

