from math import *
from typing import Any

def bfunc_1_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['carid'] != var_bindings['v2']['carid']

def bfunc_2_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs(var_bindings['v1']['timestamp'] - var_bindings['v2']['timestamp']) <= 4

def bfunc_3_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['speed'] > 12

def bfunc_4_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['speed'] > 12

def bfunc_5_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return min(abs(var_bindings['v1']['direction'] - (degrees(atan2(sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])) * cos(radians(var_bindings['v2']['latitude'])), cos(radians(var_bindings['v1']['latitude'])) * sin(radians(var_bindings['v2']['latitude'])) - sin(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])))) + 360) % 360), 360 - abs(var_bindings['v1']['direction'] - (degrees(atan2(sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])) * cos(radians(var_bindings['v2']['latitude'])), cos(radians(var_bindings['v1']['latitude'])) * sin(radians(var_bindings['v2']['latitude'])) - sin(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])))) + 360) % 360)) <= 259693170772279/8796093022208

def bfunc_6_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return min(abs(var_bindings['v2']['direction'] - (degrees(atan2(sin(radians(var_bindings['v1']['longitude'] - var_bindings['v2']['longitude'])) * cos(radians(var_bindings['v1']['latitude'])), cos(radians(var_bindings['v2']['latitude'])) * sin(radians(var_bindings['v1']['latitude'])) - sin(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v1']['longitude'] - var_bindings['v2']['longitude'])))) + 360) % 360), 360 - abs(var_bindings['v2']['direction'] - (degrees(atan2(sin(radians(var_bindings['v1']['longitude'] - var_bindings['v2']['longitude'])) * cos(radians(var_bindings['v1']['latitude'])), cos(radians(var_bindings['v2']['latitude'])) * sin(radians(var_bindings['v1']['latitude'])) - sin(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v1']['longitude'] - var_bindings['v2']['longitude'])))) + 360) % 360)) <= 259693170772279/8796093022208

def bfunc_7_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return 6371 * (2 * atan2(sqrt(sin(radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) / 2) * sin(radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) / 2) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) / 2) * sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) / 2)), sqrt(1 - (sin(radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) / 2) * sin(radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) / 2) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) / 2) * sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) / 2))))) >= 8782523676530733/1152921504606846976 * (var_bindings['v1']['speed'] + var_bindings['v2']['speed'])

