from ..linear_unit import LinearUnit
from ..unit_definition import UnitDefinition


class AreaUnit(LinearUnit):
    """
    Enum defining the area unit, without any prefix.

    Prefixes are given separately as a `MetricPrefix`, so a square kilometer is the
    square meter with kilo, and a hectare is the are with hecto.

    Attributes
    ----------
    SQUARE_METER: AreaUnit
        The square meter, a square of one meter.
    ARE: AreaUnit
        The are, 100 square meters.
    SQUARE_FOOT: AreaUnit
        The square foot, a square of one foot. It takes no prefix.
    ACRE: AreaUnit
        The international acre, 43560 square feet. It takes no prefix.
    TSUBO: AreaUnit
        The tsubo, 400/121 square meters by the Measurement Act, used for land and
        floor areas in Japan. It takes no prefix.
    JO: AreaUnit
        The jo, 1.62 square meters, the minimum per mat that Japanese real estate
        advertising rules allow. Actual mats vary by region. It takes no prefix.
    SE: AreaUnit
        The se, 30 tsubo. It takes no prefix.
    TAN: AreaUnit
        The tan, 300 tsubo. It takes no prefix.
    CHO: AreaUnit
        The cho, 3000 tsubo. It takes no prefix.
    """

    SQUARE_METER = UnitDefinition("m2", factor=1.0, is_prefixable=True, prefix_power=2)
    ARE = UnitDefinition("a", factor=100.0, is_prefixable=True)
    SQUARE_FOOT = UnitDefinition("ft2", factor=0.09290304)
    ACRE = UnitDefinition("acre", factor=4046.8564224)
    TSUBO = UnitDefinition("tsubo", factor=400 / 121)
    JO = UnitDefinition("jo", factor=1.62)
    SE = UnitDefinition("se", factor=12000 / 121)
    TAN = UnitDefinition("tan", factor=120000 / 121)
    CHO = UnitDefinition("cho", factor=1200000 / 121)
