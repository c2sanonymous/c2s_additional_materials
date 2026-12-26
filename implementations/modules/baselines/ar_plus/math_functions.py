import numpy as np
from gplearn.functions import make_function


def _protected_asin(x):
    return np.arcsin(np.clip(x, -1, 1))


def _protected_acos(x):
    return np.arccos(np.clip(x, -1, 1))


def _protected_log10(x):
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(np.abs(x) > 0.001, np.log10(np.abs(x)), 0.)


def _protected_log1p(x):
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(x > -1, np.log1p(x), 0.)


asin = make_function(function=_protected_asin, name="asin", arity=1)
acos = make_function(function=_protected_acos, name="acos", arity=1)
atan = make_function(function=np.arctan, name="atan", arity=1)
atan2 = make_function(function=np.arctan2, name="atan2", arity=2)
exp = make_function(function=np.exp, name="exp", arity=1)
log10 = make_function(function=_protected_log10, name="log10", arity=1)
log1p = make_function(function=_protected_log1p, name="log1p", arity=1)
degrees = make_function(function=np.degrees, name="degrees", arity=1)
radians = make_function(function=np.radians, name="radians", arity=1)
pow = make_function(function=np.power, name="pow", arity=2)
cbrt = make_function(function=np.cbrt, name="cbrt", arity=1)
