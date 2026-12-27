from __future__ import annotations

import numpy as np

from units import NumericArray
from units.types import as_floating_array, as_numeric_array


def test_as_numeric_array_returns_same_array() -> None:
    array: NumericArray = np.array([1.0, 2.0])
    assert as_numeric_array(array) is array


def test_as_numeric_array_keeps_integer_dtype() -> None:
    array: NumericArray = np.array([1, 2])
    assert as_numeric_array(array).dtype == array.dtype


def test_as_numeric_array_wraps_a_numpy_scalar() -> None:
    array: NumericArray = as_numeric_array(np.float32(1.5))
    assert isinstance(array, np.ndarray)
    assert array.shape == ()
    assert array.dtype == np.float32


def test_as_floating_array_converts_only_integers() -> None:
    single: NumericArray = np.array([1.0], dtype=np.float32)
    assert as_floating_array(single) is single
    assert as_floating_array(np.array([1], dtype=np.uint8)).dtype == np.float64
