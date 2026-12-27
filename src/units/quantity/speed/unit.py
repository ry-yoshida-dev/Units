from ..linear_unit import LinearUnit
from ..unit_definition import UnitDefinition


class SpeedUnit(LinearUnit):
    """
    Enum defining the speed unit.

    Attributes
    ----------
    METER_PER_SECOND: SpeedUnit
        The meter per second.
    KILOMETER_PER_HOUR: SpeedUnit
        The kilometer per hour.
    MILE_PER_HOUR: SpeedUnit
        The mile per hour.
    FOOT_PER_SECOND: SpeedUnit
        The foot per second.
    KNOT: SpeedUnit
        The knot, one nautical mile per hour.
    """

    METER_PER_SECOND = UnitDefinition("m/s", factor=1.0)
    KILOMETER_PER_HOUR = UnitDefinition("km/h", factor=1000 / 3600)
    MILE_PER_HOUR = UnitDefinition("mph", factor=0.44704)
    FOOT_PER_SECOND = UnitDefinition("ft/s", factor=0.3048)
    KNOT = UnitDefinition("kn", factor=1852 / 3600)
