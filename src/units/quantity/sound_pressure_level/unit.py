from ..linear_unit import LinearUnit
from ..unit_definition import UnitDefinition


class SoundPressureLevelUnit(LinearUnit):
    """
    Enum defining the unit of a sound pressure level.

    Attributes
    ----------
    DECIBEL: SoundPressureLevelUnit
        The decibel.
    BEL: SoundPressureLevelUnit
        The bel, 10 decibels.
    """

    DECIBEL = UnitDefinition("dB", factor=1.0)
    BEL = UnitDefinition("B", factor=10.0)
