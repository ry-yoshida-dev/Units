from ..linear_unit import LinearUnit
from ..unit_definition import UnitDefinition


class FrequencyUnit(LinearUnit):
    """
    Enum defining the frequency unit, without any prefix.

    Prefixes are given separately as a `MetricPrefix`, so a kilohertz is the hertz with
    kilo. Only the hertz takes a prefix.

    Attributes
    ----------
    HERTZ: FrequencyUnit
        The hertz, one cycle per second.
    RPM: FrequencyUnit
        The revolution per minute.
    BPM: FrequencyUnit
        The beat per minute.
    """

    HERTZ = UnitDefinition("Hz", factor=1.0, is_prefixable=True)
    RPM = UnitDefinition("rpm", factor=1 / 60)
    BPM = UnitDefinition("bpm", factor=1 / 60)
