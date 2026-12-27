"""Conversion factors checked against their exact published definitions."""

from __future__ import annotations

import math
from fractions import Fraction

import pytest

from units import (
    AngleUnit,
    AreaUnit,
    FrequencyUnit,
    LengthUnit,
    MassUnit,
    MetricPrefix,
    PressureUnit,
    SoundPressureLevelUnit,
    SpeedUnit,
    TemperatureUnit,
    TimeUnit,
    VolumeUnit,
)
from units.quantity import Unit

# International yard and pound agreement of 1959.
INCH = Fraction("0.0254")
FOOT = 12 * INCH
YARD = 3 * FOOT
MILE = 1760 * YARD
POUND = Fraction("0.45359237")
# CGPM 1901.
STANDARD_GRAVITY = Fraction("9.80665")
ATMOSPHERE = Fraction(101325)
LITER = Fraction(1, 1000)
# International nautical mile of 1929.
NAUTICAL_MILE = Fraction(1852)
# Former Measurement Act of Japan: the shaku is 10/33 m and the kan is 15/4 kg.
SHAKU = Fraction(10, 33)
SUN = SHAKU / 10
KEN = 6 * SHAKU
TSUBO = KEN**2
KAN = Fraction(15, 4) * 1000
# One sho is 4.9 sun by 4.9 sun by 2.7 sun.
SHO = Fraction("4.9") * Fraction("4.9") * Fraction("2.7") * SUN**3

EXACT_FACTORS: dict[Unit, Fraction] = {
    AngleUnit.DEGREE: Fraction(1),
    AngleUnit.ARCMINUTE: Fraction(1, 60),
    AngleUnit.ARCSECOND: Fraction(1, 3600),
    AngleUnit.GRADIAN: Fraction(360, 400),
    AngleUnit.TURN: Fraction(360),
    AreaUnit.SQUARE_METER: Fraction(1),
    AreaUnit.ARE: Fraction(100),
    AreaUnit.SQUARE_FOOT: FOOT**2,
    AreaUnit.ACRE: 43560 * FOOT**2,
    AreaUnit.TSUBO: TSUBO,
    AreaUnit.JO: Fraction("1.62"),
    AreaUnit.SE: 30 * TSUBO,
    AreaUnit.TAN: 300 * TSUBO,
    AreaUnit.CHO: 3000 * TSUBO,
    FrequencyUnit.HERTZ: Fraction(1),
    FrequencyUnit.RPM: Fraction(1, 60),
    FrequencyUnit.BPM: Fraction(1, 60),
    LengthUnit.M: Fraction(1),
    LengthUnit.INCH: INCH,
    LengthUnit.FOOT: FOOT,
    LengthUnit.YARD: YARD,
    LengthUnit.MILE: MILE,
    LengthUnit.NAUTICAL_MILE: NAUTICAL_MILE,
    LengthUnit.SUN: SUN,
    LengthUnit.SHAKU: SHAKU,
    LengthUnit.KEN: KEN,
    LengthUnit.RI: 36 * 60 * KEN,
    MassUnit.GRAM: Fraction(1),
    MassUnit.TONNE: Fraction(10**6),
    MassUnit.POUND: POUND * 1000,
    MassUnit.OUNCE: POUND * 1000 / 16,
    MassUnit.CARAT: Fraction(1, 5),
    MassUnit.MOMME: KAN / 1000,
    MassUnit.KIN: KAN / 1000 * 160,
    MassUnit.KAN: KAN,
    PressureUnit.PASCAL: Fraction(1),
    PressureUnit.BAR: Fraction(10**5),
    PressureUnit.ATMOSPHERE: ATMOSPHERE,
    PressureUnit.TORR: ATMOSPHERE / 760,
    # A millimeter of mercury of 13595.1 kg/m3 under standard gravity.
    PressureUnit.MILLIMETER_OF_MERCURY: Fraction("13.5951") * STANDARD_GRAVITY,
    PressureUnit.KILOGRAM_FORCE_PER_SQUARE_CENTIMETER: STANDARD_GRAVITY * 10**4,
    PressureUnit.POUND_PER_SQUARE_INCH: POUND * STANDARD_GRAVITY / INCH**2,
    SoundPressureLevelUnit.DECIBEL: Fraction(1),
    SoundPressureLevelUnit.BEL: Fraction(10),
    SpeedUnit.METER_PER_SECOND: Fraction(1),
    SpeedUnit.KILOMETER_PER_HOUR: Fraction(1000, 3600),
    SpeedUnit.MILE_PER_HOUR: MILE / 3600,
    SpeedUnit.FOOT_PER_SECOND: FOOT,
    SpeedUnit.KNOT: NAUTICAL_MILE / 3600,
    TemperatureUnit.KELVIN: Fraction(1),
    TemperatureUnit.CELSIUS: Fraction(1),
    TemperatureUnit.FAHRENHEIT: Fraction(5, 9),
    TemperatureUnit.RANKINE: Fraction(5, 9),
    TimeUnit.S: Fraction(1),
    TimeUnit.MIN: Fraction(60),
    TimeUnit.HR: Fraction(3600),
    TimeUnit.DAY: Fraction(86400),
    TimeUnit.WEEK: Fraction(7 * 86400),
    VolumeUnit.CUBIC_METER: Fraction(1),
    VolumeUnit.LITER: LITER,
    VolumeUnit.CUBIC_FOOT: FOOT**3,
    # 231 cubic inches.
    VolumeUnit.US_GALLON: 231 * INCH**3,
    VolumeUnit.IMPERIAL_GALLON: Fraction("4.54609") * LITER,
    VolumeUnit.GO: SHO / 10,
    VolumeUnit.SHO: SHO,
}

ONE_ROUNDING: float = 2.0**-52


def test_every_unit_except_the_irrational_radian_has_an_exact_factor() -> None:
    every_unit = {unit for enum in Unit.__subclasses__() for unit in all_units(enum)}
    assert every_unit - set(EXACT_FACTORS) == {AngleUnit.RADIAN}


def all_units(enum: type[Unit]) -> list[Unit]:
    return [
        *enum,
        *(
            unit
            for sub in enum.__subclasses__()
            if sub.__module__.startswith("units.")
            for unit in all_units(sub)
        ),
    ]


@pytest.mark.parametrize(("unit", "exact"), EXACT_FACTORS.items())
def test_factor_matches_its_definition(unit: Unit, exact: Fraction) -> None:
    assert unit.factor == pytest.approx(float(exact), rel=ONE_ROUNDING, abs=0.0)


def test_radian_factor() -> None:
    assert AngleUnit.RADIAN.factor == 180.0 / math.pi


@pytest.mark.parametrize("prefix", list(MetricPrefix))
def test_prefix_scales_the_side_of_a_square_and_a_cube(prefix: MetricPrefix) -> None:
    side = Fraction(10) ** prefix.exponent
    for unit, power in [
        (LengthUnit.M, 1),
        (AreaUnit.SQUARE_METER, 2),
        (AreaUnit.ARE, 1),
        (VolumeUnit.CUBIC_METER, 3),
        (VolumeUnit.LITER, 1),
    ]:
        exact = float(side**power * EXACT_FACTORS[unit])
        assert unit.scale(prefix) == pytest.approx(exact, rel=1e-15, abs=0.0)


def test_temperature_offsets() -> None:
    assert TemperatureUnit.CELSIUS.offset_to_absolute == 273.15
    assert TemperatureUnit.FAHRENHEIT.offset_to_absolute == 459.67
    assert TemperatureUnit.KELVIN.offset_to_absolute == 0.0
    assert TemperatureUnit.RANKINE.offset_to_absolute == 0.0
