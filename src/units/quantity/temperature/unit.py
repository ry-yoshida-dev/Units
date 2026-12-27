from ..unit import Unit
from ..unit_definition import UnitDefinition


class TemperatureUnit(Unit):
    """
    Enum defining the temperature unit.

    Unlike other units, these differ by an offset as well as a factor, so a value is
    converted to kelvin as (value + `offset_to_absolute`) * `to_kelvin_scale`.

    Attributes
    ----------
    KELVIN: TemperatureUnit
        The kelvin.
    CELSIUS: TemperatureUnit
        The degree Celsius.
    FAHRENHEIT: TemperatureUnit
        The degree Fahrenheit.
    RANKINE: TemperatureUnit
        The degree Rankine.
    """

    KELVIN = UnitDefinition("K", factor=1.0)
    CELSIUS = UnitDefinition("°C", factor=1.0, offset=273.15)
    FAHRENHEIT = UnitDefinition("°F", factor=5.0 / 9.0, offset=459.67)
    RANKINE = UnitDefinition("°R", factor=5.0 / 9.0)

    @property
    def offset_to_absolute(self) -> float:
        """
        Return the value of this unit's zero above absolute zero, in this unit.

        Returns
        -------
        float
            The offset added to a value before it is scaled to kelvin.
        """
        return self.offset

    @property
    def to_kelvin_scale(self) -> float:
        """
        Return the size of one degree of this unit in kelvin.

        Returns
        -------
        float
            The factor from an absolute value in this unit to kelvin.
        """
        return self.factor
