from ..linear_unit import LinearUnit
from ..unit_definition import UnitDefinition


class MassUnit(LinearUnit):
    """
    Enum defining the mass unit, without any prefix.

    Prefixes are given separately as a `MetricPrefix`, so a kilogram is the gram with
    kilo. Only the gram and the tonne take a prefix.

    Attributes
    ----------
    GRAM: MassUnit
        The gram.
    TONNE: MassUnit
        The metric tonne, 10^6 grams.
    POUND: MassUnit
        The international avoirdupois pound, 453.59237 grams.
    OUNCE: MassUnit
        The avoirdupois ounce, 1/16 of a pound.
    CARAT: MassUnit
        The metric carat, 0.2 grams.
    MOMME: MassUnit
        The momme, 3.75 grams.
    KIN: MassUnit
        The kin, 160 momme.
    KAN: MassUnit
        The kan, 1000 momme.
    """

    GRAM = UnitDefinition("g", factor=1.0, is_prefixable=True)
    TONNE = UnitDefinition("t", factor=1e6, is_prefixable=True)
    POUND = UnitDefinition("lb", factor=453.59237)
    OUNCE = UnitDefinition("oz", factor=28.349523125)
    CARAT = UnitDefinition("ct", factor=0.2)
    MOMME = UnitDefinition("momme", factor=3.75)
    KIN = UnitDefinition("kin", factor=600.0)
    KAN = UnitDefinition("kan", factor=3750.0)
