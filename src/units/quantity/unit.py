from enum import Enum
from typing import Self

from array_type import NumericArray

from ..prefix import MetricPrefix
from ..types import as_numeric_array
from .unit_definition import UnitDefinition


class Unit(Enum):
    """
    Base enum for units, without any prefix.

    Each member is declared with a `UnitDefinition`, such as
    `FOOT = UnitDefinition("ft", factor=0.3048)`, and is valued by its symbol, so
    `LengthUnit("ft")` is `LengthUnit.FOOT`.
    """

    _value_: str

    # Type checkers read the lookup of a member by its symbol, `LengthUnit("ft")`, as a
    # call of these, so they accept a string although a declaration must not use one.
    def __new__(cls, definition: UnitDefinition | str) -> Self:
        """Create a member valued by the symbol of its definition."""
        member = object.__new__(cls)
        member._value_ = cls._require_definition(definition).symbol
        return member

    def __init__(self, definition: UnitDefinition | str) -> None:
        self._definition: UnitDefinition = self._require_definition(definition)

    @staticmethod
    def _require_definition(definition: UnitDefinition | str) -> UnitDefinition:
        if isinstance(definition, str):
            raise TypeError(f"declare {definition!r} with a UnitDefinition")
        return definition

    @property
    def factor(self) -> float:
        """
        Return the number of base units in one of this unit, without a prefix.

        Returns
        -------
        float
            The conversion factor to the base unit, ignoring any offset.
        """
        return self._definition.factor

    @property
    def offset(self) -> float:
        """
        Return the value added to a value in this unit before scaling it.

        Returns
        -------
        float
            Zero unless the zero of this unit differs from that of the base unit.
        """
        return self._definition.offset

    @property
    def is_prefixable(self) -> bool:
        """
        Return whether this unit takes an SI prefix.

        Returns
        -------
        bool
            False for units outside the metric system, such as the tsubo.
        """
        return self._definition.is_prefixable

    @property
    def prefix_power(self) -> int:
        """
        Return the power a prefix is raised to when scaling this unit.

        Returns
        -------
        int
            2 for the square meter, whose prefix scales its side, and 1 for a unit
            whose prefix scales the unit itself.
        """
        return self._definition.prefix_power

    def validate_prefix(self, prefix: MetricPrefix) -> None:
        """
        Check that this unit takes a prefix.

        Parameters
        ----------
        prefix: MetricPrefix
            The prefix, or `MetricPrefix.NONE` for the unit itself.

        Raises
        ------
        TypeError
            If the prefix is not a `MetricPrefix`.
        ValueError
            If a prefix other than `MetricPrefix.NONE` is given to a unit that takes none.
        """
        self._require_prefix(prefix)
        if prefix is not MetricPrefix.NONE and not self.is_prefixable:
            raise ValueError(f"{self._value_} takes no prefix: {prefix.value}")

    # Takes any object, since callers without a type checker may give a string or None.
    @staticmethod
    def _require_prefix(prefix: object) -> None:
        if not isinstance(prefix, MetricPrefix):
            raise TypeError(f"prefix must be a MetricPrefix, given: {prefix!r}")

    def symbol(self, prefix: MetricPrefix = MetricPrefix.NONE) -> str:
        """
        Return the symbol of this unit with a prefix.

        Parameters
        ----------
        prefix: MetricPrefix
            The prefix, or `MetricPrefix.NONE` for the unit itself.

        Returns
        -------
        str
            The symbol, such as `km2` or `ha`.
        """
        return f"{prefix.value}{self._value_}"

    def scale(self, prefix: MetricPrefix = MetricPrefix.NONE) -> float:
        """
        Return the size of one step of this unit in the base unit of the quantity.

        Parameters
        ----------
        prefix: MetricPrefix
            The prefix, or `MetricPrefix.NONE` for the unit itself.

        Returns
        -------
        float
            Ten to the prefix exponent times `prefix_power`, times `factor`, ignoring
            any offset between the scales.

        Raises
        ------
        TypeError
            If the prefix is not a `MetricPrefix`.
        ValueError
            If a prefix other than `MetricPrefix.NONE` is given to a unit that takes none.
        """
        self.validate_prefix(prefix)
        return 10.0 ** (prefix.exponent * self.prefix_power) * self.factor

    def to_base(
        self, value: NumericArray, prefix: MetricPrefix = MetricPrefix.NONE
    ) -> NumericArray:
        """
        Convert values in this unit to the base unit of the quantity.

        Parameters
        ----------
        value: NumericArray
            The values in this unit.
        prefix: MetricPrefix
            The prefix, or `MetricPrefix.NONE` for the unit itself.

        Returns
        -------
        NumericArray
            The values in the base unit.
        """
        return as_numeric_array((value + self.offset) * self.scale(prefix))

    def from_base(
        self, value: NumericArray, prefix: MetricPrefix = MetricPrefix.NONE
    ) -> NumericArray:
        """
        Convert values in the base unit of the quantity to this unit.

        Parameters
        ----------
        value: NumericArray
            The values in the base unit.
        prefix: MetricPrefix
            The prefix, or `MetricPrefix.NONE` for the unit itself.

        Returns
        -------
        NumericArray
            The values in this unit.
        """
        return as_numeric_array(value / self.scale(prefix) - self.offset)
