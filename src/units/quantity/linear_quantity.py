from __future__ import annotations

from typing import TYPE_CHECKING, ClassVar, TypeGuard, cast, overload, override

from array_type import NumericArray

from ..types import as_floating_array, as_numeric_array
from .linear_unit import LinearUnit
from .quantity import Quantity
from .unit import Unit

if TYPE_CHECKING:
    from typing import Self


class LinearQuantity[UnitT: LinearUnit](Quantity[UnitT]):
    """
    Base container for quantities with sums and scalar products.

    Sums are returned in the base unit, or in `sum_unit` when a subclass is declared with
    one, and scalar products and quotients keep the unit and prefix. Dividing by the same
    quantity returns a plain ratio. Arithmetic with any other quantity raises `TypeError`
    unless a subclass defines it. Integer values are converted to double precision first,
    so results never overflow or wrap around.
    """

    _sum_unit: ClassVar[Unit | None] = None

    @override
    def __init_subclass__(
        cls,
        *,
        base_unit: Unit | None = None,
        is_signed: bool | None = None,
        sum_unit: Unit | None = None,
    ) -> None:
        super().__init_subclass__(base_unit=base_unit, is_signed=is_signed)
        if sum_unit is not None:
            cls._sum_unit = sum_unit

    @classmethod
    def _typed_sum_unit(cls) -> UnitT:
        return (
            cls._typed_base_unit()
            if cls._sum_unit is None
            else cast(UnitT, cls._sum_unit)
        )

    def _is_same_kind(self, other: object) -> TypeGuard[LinearQuantity[UnitT]]:
        # A subclass such as a latitude shares the unit enum of the angle it derives from.
        return isinstance(other, LinearQuantity) and type(other._base_unit) is type(
            self._base_unit
        )

    def _with_value(self, value: NumericArray) -> Self:
        return type(self)(value=value, unit=self.unit, prefix=self.prefix)

    def __add__(self, other: LinearQuantity[UnitT]) -> Self:
        """
        Add a quantity of the same kind.

        Returns
        -------
        Self
            The sum in the base unit, or in the sum unit of the quantity.
        """
        if not self._is_same_kind(other):
            return NotImplemented
        unit: UnitT = self._typed_sum_unit()
        total = as_floating_array(self.in_unit(unit)) + as_floating_array(
            other.in_unit(unit)
        )
        return type(self)(value=as_numeric_array(total), unit=unit)

    def __sub__(self, other: LinearQuantity[UnitT]) -> Self:
        """
        Subtract a quantity of the same kind.

        Returns
        -------
        Self
            The difference in the base unit, or in the sum unit of the quantity.
        """
        if not self._is_same_kind(other):
            return NotImplemented
        unit: UnitT = self._typed_sum_unit()
        difference = as_floating_array(self.in_unit(unit)) - as_floating_array(
            other.in_unit(unit)
        )
        return type(self)(value=as_numeric_array(difference), unit=unit)

    def __neg__(self) -> Self:
        """
        Negate the quantity.

        Returns
        -------
        Self
            The negated quantity in the same unit and prefix.

        Raises
        ------
        TypeError
            If the quantity is unsigned.
        """
        if not self._is_signed:
            raise TypeError(f"bad operand type for unary -: '{type(self).__name__}'")
        return self._with_value(as_numeric_array(-as_floating_array(self.value)))

    def __mul__(self, other: float | NumericArray) -> Self:
        """
        Multiply by a scalar.

        Parameters
        ----------
        other: float | NumericArray
            The scalar to multiply by.

        Returns
        -------
        Self
            The multiplied quantity in the same unit and prefix.
        """
        if isinstance(other, Quantity):
            return NotImplemented
        return self._with_value(as_numeric_array(as_floating_array(self.value) * other))

    def __rmul__(self, other: float | NumericArray) -> Self:
        """
        Multiply by a scalar (right multiplication).

        Parameters
        ----------
        other: float | NumericArray
            The scalar to multiply by.

        Returns
        -------
        Self
            The multiplied quantity in the same unit and prefix.
        """
        if isinstance(other, Quantity):
            return NotImplemented
        return self * other

    @overload
    def __truediv__(self, other: LinearQuantity[UnitT]) -> NumericArray: ...

    @overload
    def __truediv__(self, other: float | NumericArray) -> Self: ...

    def __truediv__(
        self, other: LinearQuantity[UnitT] | float | NumericArray
    ) -> Self | NumericArray:
        """
        Divide by a quantity of the same kind or a scalar.

        Parameters
        ----------
        other: LinearQuantity[UnitT] | float | NumericArray
            The quantity or scalar to divide by.

        Returns
        -------
        Self | NumericArray
            If dividing by the same quantity, returns a NumericArray (ratio).
            If dividing by float or NumericArray, returns the quantity in the same unit
            and prefix.
        """
        if self._is_same_kind(other):
            return as_numeric_array(self.base_value / other.base_value)
        if isinstance(other, Quantity):
            return NotImplemented
        return self._with_value(as_numeric_array(as_floating_array(self.value) / other))
