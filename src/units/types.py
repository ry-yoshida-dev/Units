"""Narrowing helper for NumPy arrays of physical quantity values."""

from typing import cast

import numpy as np
from array_type import NumericArray
from numpy.typing import NDArray


def as_numeric_array(array: NDArray[np.number]) -> NumericArray:
    """Narrow a NumPy numeric array to integer or floating dtype."""
    return cast(NumericArray, array)
