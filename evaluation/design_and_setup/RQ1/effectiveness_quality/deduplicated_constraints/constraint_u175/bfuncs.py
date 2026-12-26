from math import *
from typing import Any

def bfunc_1_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['carid'] == var_bindings['v2']['carid']

def bfunc_1_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['grpid'] == var_bindings['v1']['grpid'] + 3

def bfunc_1_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] > var_bindings['v1']['timestamp']

def bfunc_1_c4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['speed'] >= 60

def bfunc_1_c5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['speed'] >= 60

def bfunc_1_c6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs((var_bindings['v1']['direction'] - var_bindings['v2']['direction'] + 180) % 360 - 180) <= 44999999/1000000

def bfunc_1_c7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return 2 * 6371 * asin(sqrt(pow(sin((radians(var_bindings['v2']['latitude']) - radians(var_bindings['v1']['latitude'])) / 2), 2) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * pow(sin((radians(var_bindings['v2']['longitude']) - radians(var_bindings['v1']['longitude'])) / 2), 2))) >= 8998428557517083/4503599627370496

def bfunc_2_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs((degrees(atan2(sin(radians(var_bindings['v2']['longitude']) - radians(var_bindings['v1']['longitude'])) * cos(radians(var_bindings['v2']['latitude'])), cos(radians(var_bindings['v1']['latitude'])) * sin(radians(var_bindings['v2']['latitude'])) - sin(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v2']['longitude']) - radians(var_bindings['v1']['longitude'])))) - degrees(atan2(sin(radians(var_bindings['v1']['direction'])) + sin(radians(var_bindings['v2']['direction'])), cos(radians(var_bindings['v1']['direction'])) + cos(radians(var_bindings['v2']['direction'])))) + 180) % 360 - 180) <= 3665732407268475/35184372088832

