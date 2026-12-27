from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, ClassVar, cast, override

import numpy as np
from array_type import NumericArray

from ..prefix import MetricPrefix
from ..types import as_floating_array, as_numeric_array
from .unit import Unit

if TYPE_CHECKING:
    from typing import Self

EQUALITY_TOLERANCE: float = 1e-9
# Two single-precision conversions of one value differ by a few units in the last place.
EQUALITY_TOLERANCE_EPSILONS: int = 8


@dataclass
class Quantity[UnitT: Unit]:
    """
    Base container for the values of a physical quantity.

    Subclasses are declared with the unit their arithmetic results are expressed in and
    whether they accept negative values, such as
    `class Length(LinearQuantity[LengthUnit], base_unit=LengthUnit.M, is_signed=False)`.

    Parameters
    ----------
    value: NumericArray
        The integer or floating values of the quantity. A plain number is stored as a
        zero-dimensional array.
    unit: UnitT
        The unit of the values.
    prefix: MetricPrefix
        The prefix of the unit, or `MetricPrefix.NONE` for the unit itself.

    Raises
    ------
    TypeError
        If the values are neither integers nor floating-point numbers, the unit belongs
        to another quantity, or the prefix is not a `MetricPrefix`.
    ValueError
        If a negative value is given to an unsigned quantity, or a prefix is given to a
        unit that takes none.
    """

    value: NumericArray
    unit: UnitT
    prefix: MetricPrefix = MetricPrefix.NONE

    _base_unit: ClassVar[Unit]
    _is_signed: ClassVar[bool] = True

    # Makes NumPy defer to `__rmul__` instead of multiplying element by element.
    __array_ufunc__: ClassVar[None] = None

    def __init_subclass__(
        cls, *, base_unit: Unit | None = None, is_signed: bool | None = None
    ) -> None:
        super().__init_subclass__()
        if base_unit is not None:
            cls._base_unit = base_unit
        if is_signed is not None:
            cls._is_signed = is_signed

    def __post_init__(self) -> None:
        self.value = self._validated_value(self.value)
        self._validate_unit(self.unit)
        if not self._is_signed and np.any(self.value < 0):
            raise ValueError(f"{type(self).__name__} value must not be negative")
        self.unit.validate_prefix(self.prefix)

    @classmethod
    def _typed_base_unit(cls) -> UnitT:
        # A ClassVar cannot be typed by the class type parameter, so the unit given to
        # `__init_subclass__` is narrowed here. `__post_init__` checks every unit against it.
        return cast(UnitT, cls._base_unit)

    @classmethod
    def _validated_value(cls, value: NumericArray) -> NumericArray:
        array: NumericArray = as_numeric_array(value)
        # Signed, unsigned and floating; `np.integer` would also match a timedelta.
        if array.dtype.kind not in "iuf":
            raise TypeError(
                f"{cls.__name__} takes integer or floating values, given: {array.dtype}"
            )
        return array

    def _validate_unit(self, unit: Unit) -> None:
        unit_type: type[Unit] = type(self._base_unit)
        if not isinstance(unit, unit_type):
            raise TypeError(
                f"{type(self).__name__} takes a {unit_type.__name__}, given: {unit!r}"
            )

    @classmethod
    def from_base(cls, value: NumericArray) -> Self:
        """
        Build a quantity from values in its base unit.

        Parameters
        ----------
        value: NumericArray
            The values in the base unit.

        Returns
        -------
        Self
            The quantity in its base unit.
        """
        return cls(value=value, unit=cls._typed_base_unit())

    @property
    def base_value(self) -> NumericArray:
        """
        Return the values in the base unit.

        Returns
        -------
        NumericArray
            The values in the base unit.
        """
        return self.unit.to_base(self.value, self.prefix)

    def in_unit(
        self, unit: UnitT, prefix: MetricPrefix = MetricPrefix.NONE
    ) -> NumericArray:
        """
        Return the values in a unit and prefix.

        Parameters
        ----------
        unit: UnitT
            The unit to express the values in.
        prefix: MetricPrefix
            The prefix of that unit, or `MetricPrefix.NONE` for the unit itself.

        Returns
        -------
        NumericArray
            A new array of the values in that unit and prefix.

        Raises
        ------
        TypeError
            If the unit belongs to another quantity.
        ValueError
            If a prefix is given to a unit that takes none.
        """
        self._validate_unit(unit)
        if unit == self.unit and prefix == self.prefix:
            return as_numeric_array(np.copy(self.value))
        return unit.from_base(self.base_value, prefix)

    def convert_unit(
        self,
        converted_unit: UnitT | None = None,
        converted_prefix: MetricPrefix = MetricPrefix.NONE,
    ) -> None:
        """
        Convert the unit and prefix in place.

        Parameters
        ----------
        converted_unit: UnitT | None
            The unit to convert to, or None for the base unit.
        converted_prefix: MetricPrefix
            The prefix of that unit, or `MetricPrefix.NONE` for the unit itself.

        Raises
        ------
        TypeError
            If the unit belongs to another quantity.
        ValueError
            If a prefix is given to a unit that takes none.
        """
        unit: UnitT = (
            self._typed_base_unit() if converted_unit is None else converted_unit
        )
        if unit == self.unit and converted_prefix == self.prefix:
            return
        self.value = self.in_unit(unit, converted_prefix)
        self.unit = unit
        self.prefix = converted_prefix

    @override
    def __eq__(self, other: object) -> bool:
        """
        Compare with another quantity of the same type in its base unit.

        The absolute tolerance follows the finer of the two units, since a fixed one in the
        base unit would make small values such as 1 nm and 2 nm equal. Values stored in less
        than double precision are compared as closely as their dtype can represent them.
        """
        if type(other) is not type(self):
            return False
        if self.value.shape != other.value.shape:
            return False
        base_value: NumericArray = self.base_value
        other_base_value: NumericArray = other.base_value
        tolerance: float = max(
            EQUALITY_TOLERANCE,
            *(
                EQUALITY_TOLERANCE_EPSILONS
                * float(np.finfo(as_floating_array(array).dtype).eps)
                for array in (base_value, other_base_value)
            ),
        )
        return bool(
            np.allclose(
                base_value,
                other_base_value,
                rtol=tolerance,
                atol=tolerance
                * min(self.unit.scale(self.prefix), other.unit.scale(other.prefix)),
            )
        )

    @override
    def __str__(self) -> str:
        """Return the values with the prefixed unit symbol."""
        return f"{self.value} {self.unit.symbol(self.prefix)}"

    @override
    def __repr__(self) -> str:
        """Return the values with the unit and prefix members."""
        return f"{type(self).__name__}(value={self.value}, unit={self.unit}, prefix={self.prefix})"
