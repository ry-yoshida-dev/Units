import math

from ..linear_unit import LinearUnit
from ..unit_definition import UnitDefinition


class AngleUnit(LinearUnit):
    """
    Enum defining the angle unit.

    Attributes
    ----------
    DEGREE: AngleUnit
        The angle unit is degree.
    ARCMINUTE: AngleUnit
        The angle unit is arcminute, 1/60 of a degree.
    ARCSECOND: AngleUnit
        The angle unit is arcsecond, 1/60 of an arcminute.
    RADIAN: AngleUnit
        The angle unit is radian.
    GRADIAN: AngleUnit
        The angle unit is gradian, 1/400 of a turn.
    TURN: AngleUnit
        The angle unit is turn, a full revolution of 360 degrees.
    """

    DEGREE = UnitDefinition("degree", factor=1.0)
    ARCMINUTE = UnitDefinition("arcminute", factor=1.0 / 60.0)
    ARCSECOND = UnitDefinition("arcsecond", factor=1.0 / 3600.0)
    RADIAN = UnitDefinition("radian", factor=math.degrees(1.0))
    GRADIAN = UnitDefinition("gradian", factor=0.9)
    TURN = UnitDefinition("turn", factor=360.0)

    @property
    def as_upper(self) -> str:
        """Return the symbol in upper case."""
        return str(self.value).upper()

    @property
    def as_lower(self) -> str:
        """Return the symbol in lower case."""
        return str(self.value).lower()

    @property
    def is_degree(self) -> bool:
        """Return whether this unit is the degree."""
        return self is AngleUnit.DEGREE

    @property
    def is_radian(self) -> bool:
        """Return whether this unit is the radian."""
        return self is AngleUnit.RADIAN
