from dataclasses import dataclass


@dataclass(frozen=True)
class UnitDefinition:
    """
    Definition of one unit relative to the base unit of its quantity.

    A value in the unit is converted to the base unit as (value + `offset`) * `factor`.

    Parameters
    ----------
    symbol : str
        The symbol of the unit, which is also the value of its enum member.
    factor : float
        The number of base units in one of this unit, without a prefix.
    offset : float
        The value added before scaling, for a scale whose zero is not the zero of the
        base unit, such as 273.15 for the degree Celsius.
    is_prefixable : bool
        Whether the unit takes an SI prefix.
    prefix_power : int
        The power a prefix is raised to, such as 2 for the square meter, whose prefix
        scales its side.
    """

    symbol: str
    factor: float
    offset: float = 0.0
    is_prefixable: bool = False
    prefix_power: int = 1
