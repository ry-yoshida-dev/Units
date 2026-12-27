"""Narrowing and conversion helpers for NumPy arrays of physical quantity values."""

from typing import cast

import numpy as np
from array_type import FloatArray, NumericArray
from numpy.typing import NDArray


def as_numeric_array(array: NDArray[np.number] | np.number) -> NumericArray:
    """
    Narrow a NumPy numeric value to an integer or floating array.

    NumPy returns a scalar instead of an array from arithmetic on zero-dimensional
    arrays, so a scalar is wrapped back into one.

    Parameters
    ----------
    array : NDArray[np.number] | np.number
        The array, or the scalar NumPy returned in place of a zero-dimensional one.

    Returns
    -------
    NumericArray
        The same array, or the scalar as a zero-dimensional array.
    """
    return cast(NumericArray, np.asanyarray(array))


def as_floating_array(array: NumericArray) -> FloatArray:
    """
    Convert integers to double precision, so that arithmetic on them cannot overflow.

    Parameters
    ----------
    array : NumericArray
        The integer or floating array.

    Returns
    -------
    FloatArray
        The same array if it is floating, or a new ``float64`` array of the integers.
    """
    if np.issubdtype(array.dtype, np.floating):
        return cast(FloatArray, array)
    return array.astype(np.float64)
