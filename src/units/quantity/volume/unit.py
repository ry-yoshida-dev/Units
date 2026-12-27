from ..linear_unit import LinearUnit
from ..unit_definition import UnitDefinition


class VolumeUnit(LinearUnit):
    """
    Enum defining the volume unit, without any prefix.

    Prefixes are given separately as a `MetricPrefix`, so a cubic centimeter is the
    cubic meter with centi, and a milliliter is the liter with milli.

    Attributes
    ----------
    CUBIC_METER: VolumeUnit
        The cubic meter, a cube of one meter.
    LITER: VolumeUnit
        The liter, 10^-3 cubic meters.
    CUBIC_FOOT: VolumeUnit
        The cubic foot, a cube of one foot. It takes no prefix.
    US_GALLON: VolumeUnit
        The US liquid gallon, 3.785411784 liters. It takes no prefix.
    IMPERIAL_GALLON: VolumeUnit
        The imperial gallon, 4.54609 liters. It takes no prefix.
    GO: VolumeUnit
        The go, 1/10 of a sho. It takes no prefix.
    SHO: VolumeUnit
        The sho, 2401/1331 liters. It takes no prefix.
    """

    CUBIC_METER = UnitDefinition("m3", factor=1.0, is_prefixable=True, prefix_power=3)
    LITER = UnitDefinition("L", factor=1e-3, is_prefixable=True)
    CUBIC_FOOT = UnitDefinition("ft3", factor=0.028316846592)
    US_GALLON = UnitDefinition("gal", factor=3.785411784e-3)
    IMPERIAL_GALLON = UnitDefinition("imp gal", factor=4.54609e-3)
    GO = UnitDefinition("go", factor=2401 / 13310000)
    SHO = UnitDefinition("sho", factor=2401 / 1331000)
