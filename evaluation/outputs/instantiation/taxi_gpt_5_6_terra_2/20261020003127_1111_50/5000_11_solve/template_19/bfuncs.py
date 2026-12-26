from math import *
from typing import Any

def bfunc_1_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['carid'] == var_bindings['v2']['carid']

def bfunc_2_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['grpid'] == var_bindings['v1']['grpid'] + 1

def bfunc_3_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['speed'] >= 31

def bfunc_3_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['speed'] >= 31

def bfunc_4_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return 6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) / 2) * sin(radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) / 2) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) / 2) * sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) / 2)), sqrt(1 - (sin(radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) / 2) * sin(radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) / 2) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) / 2) * sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) / 2)))) >= 7542803701830423/9007199254740992

def bfunc_5_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs((var_bindings['v2']['direction'] - var_bindings['v1']['direction'] + 540) % 360 - 180) >= 90

def bfunc_5_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs((var_bindings['v2']['direction'] - var_bindings['v1']['direction'] + 540) % 360 - 180) <= 90

def bfunc_6_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return (var_bindings['v2']['direction'] - var_bindings['v1']['direction'] + 540) % 360 - 180 > 0

def bfunc_6_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return ((degrees(atan2(sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])) * cos(radians(var_bindings['v2']['latitude'])), cos(radians(var_bindings['v1']['latitude'])) * sin(radians(var_bindings['v2']['latitude'])) - sin(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])))) + 360) % 360 - var_bindings['v1']['direction'] + 540) % 360 - 180 >= -5550889750538041/70368744177664

def bfunc_6_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return ((degrees(atan2(sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])) * cos(radians(var_bindings['v2']['latitude'])), cos(radians(var_bindings['v1']['latitude'])) * sin(radians(var_bindings['v2']['latitude'])) - sin(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])))) + 360) % 360 - var_bindings['v1']['direction'] + 540) % 360 - 180 <= (var_bindings['v2']['direction'] - var_bindings['v1']['direction'] + 540) % 360 - 180 + 5550889750538041/70368744177664

def bfunc_6_c4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return (var_bindings['v2']['direction'] - var_bindings['v1']['direction'] + 540) % 360 - 180 < 0

def bfunc_6_c5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return ((degrees(atan2(sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])) * cos(radians(var_bindings['v2']['latitude'])), cos(radians(var_bindings['v1']['latitude'])) * sin(radians(var_bindings['v2']['latitude'])) - sin(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])))) + 360) % 360 - var_bindings['v1']['direction'] + 540) % 360 - 180 <= 5550889750538041/70368744177664

def bfunc_6_c6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return ((degrees(atan2(sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])) * cos(radians(var_bindings['v2']['latitude'])), cos(radians(var_bindings['v1']['latitude'])) * sin(radians(var_bindings['v2']['latitude'])) - sin(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])))) + 360) % 360 - var_bindings['v1']['direction'] + 540) % 360 - 180 >= (var_bindings['v2']['direction'] - var_bindings['v1']['direction'] + 540) % 360 - 180 - 5550889750538041/70368744177664

