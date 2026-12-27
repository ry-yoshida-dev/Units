from ..linear_unit import LinearUnit
from ..unit_definition import UnitDefinition


class LengthUnit(LinearUnit):
    """
    Enum defining the length unit, without any prefix.

    Prefixes are given separately as a `MetricPrefix`, so a kilometer is the meter
    with kilo. Only the meter takes a prefix.

    Attributes
    ----------
    M: LengthUnit
        The meter.
    INCH: LengthUnit
        The inch, 25.4 millimeters.
    FOOT: LengthUnit
        The foot, 12 inches.
    YARD: LengthUnit
        The yard, 3 feet.
    MILE: LengthUnit
        The mile, 1760 yards.
    NAUTICAL_MILE: LengthUnit
        The nautical mile, 1852 meters.
    SUN: LengthUnit
        The sun, 1/10 of a shaku.
    SHAKU: LengthUnit
        The shaku, 10/33 meters by the Measurement Act of Japan.
    KEN: LengthUnit
        The ken, 6 shaku, the side of a square of one tsubo.
    RI: LengthUnit
        The ri, 12960 shaku.
    """

    M = UnitDefinition("m", factor=1.0, is_prefixable=True)
    INCH = UnitDefinition("inch", factor=0.0254)
    FOOT = UnitDefinition("ft", factor=0.3048)
    YARD = UnitDefinition("yd", factor=0.9144)
    MILE = UnitDefinition("mi", factor=1609.344)
    NAUTICAL_MILE = UnitDefinition("nmi", factor=1852.0)
    SUN = UnitDefinition("sun", factor=1 / 33)
    SHAKU = UnitDefinition("shaku", factor=10 / 33)
    KEN = UnitDefinition("ken", factor=20 / 11)
    RI = UnitDefinition("ri", factor=43200 / 11)
