from collections.abc import Sequence

import numpy as np
import sympy as sp

from lib.types import FloatArray, InputFunction

from .sp import U, X, f

_model_func = sp.lambdify([X, U], f, modules="numpy")


def model(
    t: float,
    y: FloatArray,
    u: Sequence[InputFunction],
) -> FloatArray:
    u_values = np.array([func(t) for func in u], dtype=np.float64)

    dydt = _model_func(y, u_values)

    return np.asarray(dydt, dtype=np.float64).flatten()
