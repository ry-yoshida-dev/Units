from typing import override

from array_type import NumericArray

from ..prefix import MetricPrefix
from ..types import as_numeric_array
from .unit import Unit


class LinearUnit(Unit):
    """
    Base enum for units that differ from the base unit only by a factor.

    Their definitions leave `offset` at zero.
    """

    def prefixed_factor(self, prefix: MetricPrefix = MetricPrefix.NONE) -> float:
        """
        Return the number of base units in one of this unit with a prefix.

        Parameters
        ----------
        prefix: MetricPrefix
            The prefix, or `MetricPrefix.NONE` for the unit itself.

        Returns
        -------
        float
            The `scale` of the unit, which is its whole conversion without an offset.
        """
        return self.scale(prefix)

    # Skipping the zero offset avoids a second array and keeps the sign of -0.0.
    @override
    def to_base(
        self, value: NumericArray, prefix: MetricPrefix = MetricPrefix.NONE
    ) -> NumericArray:
        return as_numeric_array(value * self.scale(prefix))

    @override
    def from_base(
        self, value: NumericArray, prefix: MetricPrefix = MetricPrefix.NONE
    ) -> NumericArray:
        return as_numeric_array(value / self.scale(prefix))
