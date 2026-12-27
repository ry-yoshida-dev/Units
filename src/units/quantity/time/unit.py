from ..linear_unit import LinearUnit
from ..unit_definition import UnitDefinition


class TimeUnit(LinearUnit):
    """
    Enum defining the time unit, without any prefix.

    Prefixes are given separately as a `MetricPrefix`, so a millisecond is the second
    with milli. Only the second takes a prefix.

    Attributes
    ----------
    S: TimeUnit
        The second.
    MIN: TimeUnit
        The minute.
    HR: TimeUnit
        The hour.
    DAY: TimeUnit
        The day, 24 hours.
    WEEK: TimeUnit
        The week, 7 days.
    """

    S = UnitDefinition("s", factor=1.0, is_prefixable=True)
    MIN = UnitDefinition("min", factor=60.0)
    HR = UnitDefinition("h", factor=3600.0)
    DAY = UnitDefinition("day", factor=86400.0)
    WEEK = UnitDefinition("week", factor=604800.0)
