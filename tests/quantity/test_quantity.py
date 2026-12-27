from __future__ import annotations

from typing import cast

import numpy as np
import pytest

import units
from units.quantity import (
    LinearQuantity,
    LinearUnit,
    Quantity,
    Unit,
    UnitDefinition,
)


def all_subclasses(cls: type[object]) -> list[type[object]]:
    return [
        found for sub in cls.__subclasses__() for found in [sub, *all_subclasses(sub)]
    ]


# The quantities are found at runtime, so each is typed by the base it derives from.
QUANTITIES: list[type[Quantity[Unit]]] = [
    cast("type[Quantity[Unit]]", cls)
    for cls in all_subclasses(Quantity)
    if hasattr(cls, "_base_unit")
]
LINEAR_QUANTITIES: list[type[LinearQuantity[LinearUnit]]] = [
    cast("type[LinearQuantity[LinearUnit]]", cls)
    for cls in QUANTITIES
    if issubclass(cls, LinearQuantity)
]


def base_unit[UnitT: Unit](quantity: type[Quantity[UnitT]]) -> UnitT:
    return quantity.from_base(np.array([0.0])).unit


def unit_enum[UnitT: Unit](quantity: type[Quantity[UnitT]]) -> type[UnitT]:
    return type(base_unit(quantity))


def class_name(cls: type[object]) -> str:
    return cls.__name__


def test_every_quantity_and_its_unit_are_exported() -> None:
    assert len(QUANTITIES) >= 11
    for quantity in QUANTITIES:
        assert getattr(units, quantity.__name__) is quantity
        assert getattr(units, unit_enum(quantity).__name__) is unit_enum(quantity)


@pytest.mark.parametrize("quantity", QUANTITIES, ids=class_name)
def test_every_unit_round_trips_through_the_base_unit(
    quantity: type[Quantity[Unit]],
) -> None:
    for unit in unit_enum(quantity):
        value = quantity(value=np.array([300.0, 500.0]), unit=unit)
        restored = quantity.from_base(value.base_value)
        restored.convert_unit(unit)
        assert restored.unit is unit
        assert np.allclose(restored.value, value.value)


@pytest.mark.parametrize("quantity", QUANTITIES, ids=class_name)
def test_convert_unit_defaults_to_the_base_unit(quantity: type[Quantity[Unit]]) -> None:
    for unit in unit_enum(quantity):
        value = quantity(value=np.array([300.0]), unit=unit)
        value.convert_unit()
        assert value.unit is base_unit(quantity)
        assert value == quantity(value=np.array([300.0]), unit=unit)


@pytest.mark.parametrize("quantity", LINEAR_QUANTITIES, ids=class_name)
def test_the_base_unit_of_a_linear_quantity_has_a_factor_of_one(
    quantity: type[LinearQuantity[LinearUnit]],
) -> None:
    assert base_unit(quantity).factor == 1


@pytest.mark.parametrize("quantity", LINEAR_QUANTITIES, ids=class_name)
def test_scalar_arithmetic_keeps_the_unit(
    quantity: type[LinearQuantity[LinearUnit]],
) -> None:
    for unit in unit_enum(quantity):
        value = quantity(value=np.array([2.0]), unit=unit)
        for result in [value * 2.0, 2.0 * value, value / 2.0]:
            assert type(result) is quantity
            assert result.unit is unit
        assert np.allclose(value / value, np.array([1.0]))


@pytest.mark.parametrize("quantity", QUANTITIES, ids=class_name)
def test_every_unit_has_a_symbol(quantity: type[Quantity[Unit]]) -> None:
    for unit in unit_enum(quantity):
        assert isinstance(unit.symbol(), str) and unit.symbol()


@pytest.mark.parametrize("quantity", QUANTITIES, ids=class_name)
def test_a_unit_of_another_quantity_is_rejected(quantity: type[Quantity[Unit]]) -> None:
    is_mass: bool = quantity is units.Mass
    other_unit: Unit = units.LengthUnit.M if is_mass else units.MassUnit.GRAM
    with pytest.raises(TypeError, match="takes a"):
        _ = quantity(value=np.array([1.0]), unit=other_unit)
    value = quantity(value=np.array([1.0]), unit=base_unit(quantity))
    with pytest.raises(TypeError, match="takes a"):
        _ = value.in_unit(other_unit)
    with pytest.raises(TypeError, match="takes a"):
        value.convert_unit(other_unit)
    assert value.unit is base_unit(quantity)


@pytest.mark.parametrize(
    ("small", "other"),
    [
        (
            units.Length(np.array([1.0]), units.LengthUnit.M, units.MetricPrefix.NANO),
            units.Length(np.array([2.0]), units.LengthUnit.M, units.MetricPrefix.NANO),
        ),
        (
            units.Length(np.array([1.0]), units.LengthUnit.M, units.MetricPrefix.NANO),
            units.Length(np.array([0.0]), units.LengthUnit.M),
        ),
        (
            units.Time(np.array([1.0]), units.TimeUnit.S, units.MetricPrefix.NANO),
            units.Time(np.array([1.5]), units.TimeUnit.S, units.MetricPrefix.NANO),
        ),
        (
            units.Volume(
                np.array([1.0]), units.VolumeUnit.CUBIC_METER, units.MetricPrefix.MILLI
            ),
            units.Volume(
                np.array([2.0]), units.VolumeUnit.CUBIC_METER, units.MetricPrefix.MILLI
            ),
        ),
        (
            units.Area(
                np.array([1.0]), units.AreaUnit.SQUARE_METER, units.MetricPrefix.MICRO
            ),
            units.Area(
                np.array([900.0]), units.AreaUnit.SQUARE_METER, units.MetricPrefix.MICRO
            ),
        ),
        (
            units.Mass(np.array([1.0]), units.MassUnit.GRAM, units.MetricPrefix.NANO),
            units.Mass(np.array([2.0]), units.MassUnit.GRAM, units.MetricPrefix.NANO),
        ),
        (
            units.Length(np.array([100000.0]), units.LengthUnit.M),
            units.Length(np.array([100000.5]), units.LengthUnit.M),
        ),
    ],
)
def test_equality_tells_apart_different_values_at_any_scale(
    small: object, other: object
) -> None:
    assert small != other


def test_equality_ignores_floating_point_noise_across_units() -> None:
    assert units.Length(
        np.array([1.0]), units.LengthUnit.M, units.MetricPrefix.NANO
    ) == units.Length(np.array([1e-9]), units.LengthUnit.M)
    assert units.Length(np.array([0.1 + 0.2]), units.LengthUnit.M) == units.Length(
        np.array([0.3]), units.LengthUnit.M
    )


@pytest.mark.parametrize("quantity", QUANTITIES, ids=class_name)
def test_in_unit_never_shares_memory_with_the_quantity(
    quantity: type[Quantity[Unit]],
) -> None:
    value = quantity(value=np.array([1.0]), unit=base_unit(quantity))
    result = value.in_unit(base_unit(quantity))
    result[0] = 99.0
    assert value.value[0] == 1.0


@pytest.mark.parametrize("quantity", LINEAR_QUANTITIES, ids=class_name)
def test_an_array_times_a_quantity_is_a_quantity(
    quantity: type[LinearQuantity[LinearUnit]],
) -> None:
    value = quantity(value=np.array([1.0, 2.0]), unit=base_unit(quantity))
    # NumPy's stubs cannot see that it defers to `__rmul__`, so the result is checked.
    result = cast("object", np.array([2.0, 3.0]) * value)
    assert type(result) is quantity
    assert isinstance(result, LinearQuantity)
    assert np.allclose(result.value, np.array([2.0, 6.0]))


def test_an_array_divided_by_a_quantity_is_rejected() -> None:
    with pytest.raises(TypeError):
        _ = cast(
            "object", np.array([1.0]) / units.Time(np.array([2.0]), units.TimeUnit.S)
        )


@pytest.mark.parametrize("quantity", LINEAR_QUANTITIES, ids=class_name)
def test_negation_is_defined_only_for_signed_quantities(
    quantity: type[LinearQuantity[LinearUnit]],
) -> None:
    value = quantity(value=np.array([0.0]), unit=base_unit(quantity))
    if quantity._is_signed:  # pyright: ignore[reportPrivateUsage]
        assert type(-value) is quantity
    else:
        with pytest.raises(TypeError, match="unary"):
            _ = -value


def test_a_subclass_inherits_whether_it_is_signed() -> None:
    class Height(units.Length):
        pass

    with pytest.raises(ValueError, match="must not be negative"):
        _ = Height(np.array([-1.0]), units.LengthUnit.M)


def test_equality_allows_noise_around_zero_in_the_scale_of_the_unit() -> None:
    assert units.Length(
        np.array([abs(0.3 - 0.1 - 0.2)]), units.LengthUnit.M
    ) == units.Length(np.array([0.0]), units.LengthUnit.M)


@pytest.mark.parametrize(
    ("unit", "expected"),
    [
        (units.TemperatureUnit.CELSIUS, 1.0),
        (units.TemperatureUnit.FAHRENHEIT, 5.0 / 9.0),
        (units.LengthUnit.FOOT, 0.3048),
    ],
)
def test_scale_ignores_the_offset_of_the_unit(unit: Unit, expected: float) -> None:
    assert unit.scale() == pytest.approx(expected)


def test_scale_includes_the_prefix() -> None:
    assert units.AreaUnit.SQUARE_METER.scale(units.MetricPrefix.KILO) == pytest.approx(
        1e6
    )


def test_a_unit_is_found_by_its_symbol() -> None:
    assert units.LengthUnit("ft") is units.LengthUnit.FOOT
    assert units.LengthUnit.FOOT.value == "ft"


@pytest.mark.parametrize("quantity", QUANTITIES, ids=class_name)
def test_a_prefix_that_is_not_a_metric_prefix_is_rejected(
    quantity: type[Quantity[Unit]],
) -> None:
    for prefix in ["k", None]:
        with pytest.raises(TypeError, match="must be a MetricPrefix"):
            _ = quantity(
                value=np.array([1.0]),
                unit=base_unit(quantity),
                prefix=prefix,  # type: ignore[arg-type]  # pyright: ignore[reportArgumentType]
            )


@pytest.mark.parametrize(
    "values", [[True], [1 + 2j], ["1"], [None], [np.timedelta64(1, "s")]]
)
def test_values_that_are_not_real_numbers_are_rejected(values: list[object]) -> None:
    with pytest.raises(TypeError, match="integer or floating"):
        _ = units.Time(value=np.array(values), unit=units.TimeUnit.S)


# Angle is the only quantity limited to one-dimensional arrays.
SCALAR_QUANTITIES: list[type[Quantity[Unit]]] = [
    quantity for quantity in QUANTITIES if quantity is not units.Angle
]


@pytest.mark.parametrize("quantity", SCALAR_QUANTITIES, ids=class_name)
def test_a_scalar_stays_a_zero_dimensional_array(
    quantity: type[Quantity[Unit]],
) -> None:
    number: float = 300.0
    for scalar in [
        quantity(
            value=number,  # type: ignore[arg-type]  # pyright: ignore[reportArgumentType]
            unit=base_unit(quantity),
        ),
        quantity(value=np.array(number), unit=base_unit(quantity)),
    ]:
        assert scalar == quantity(value=np.array(number), unit=base_unit(quantity))
        for unit in unit_enum(quantity):
            converted = scalar.in_unit(unit)
            assert isinstance(converted, np.ndarray)
            assert converted.shape == ()
            assert np.allclose(quantity(converted, unit).base_value, number)


@pytest.mark.parametrize("quantity", QUANTITIES, ids=class_name)
@pytest.mark.parametrize("dtype", [np.float32, np.float64])
def test_conversion_keeps_the_floating_dtype(
    quantity: type[Quantity[Unit]], dtype: type[np.floating]
) -> None:
    for unit in unit_enum(quantity):
        value = quantity(value=np.array([300.0], dtype=dtype), unit=unit)
        assert value.base_value.dtype == dtype
        assert value.in_unit(base_unit(quantity)).dtype == dtype
        restored = quantity.from_base(value.base_value)
        restored.convert_unit(unit)
        assert restored.value.dtype == dtype
        assert restored == value


@pytest.mark.parametrize("quantity", LINEAR_QUANTITIES, ids=class_name)
@pytest.mark.parametrize("dtype", [np.uint8, np.int8, np.int32, np.int64])
def test_arithmetic_on_integers_does_not_wrap_around(
    quantity: type[LinearQuantity[LinearUnit]], dtype: type[np.integer]
) -> None:
    large = int(np.iinfo(dtype).max)
    for unit in unit_enum(quantity):
        value = quantity(value=np.array([large], dtype=dtype), unit=unit)
        expected = np.array([large * 4.0])
        assert np.allclose((value * 4).value, expected)
        assert np.allclose((4 * value).value, expected)
        assert np.allclose((value * np.array([4], dtype=dtype)).value, expected)
        assert np.allclose((value + value).in_unit(unit), expected / 2.0)
        assert np.allclose((value - value).value, np.array([0.0]))


def test_negating_unsigned_integers_does_not_wrap_around() -> None:
    value = units.Time(np.array([1, 200], dtype=np.uint8), units.TimeUnit.S)
    assert np.array_equal((-value).second, np.array([-1.0, -200.0]))


def test_in_unit_keeps_integers_exact_in_their_own_unit() -> None:
    nanoseconds = np.array([2**60 + 1], dtype=np.int64)
    value = units.Time(nanoseconds, units.TimeUnit.S, units.MetricPrefix.NANO)
    assert np.array_equal(value.nanosecond, nanoseconds)


def test_missing_values_pass_through_a_conversion() -> None:
    length = units.Length(np.array([1.0, np.nan]), units.LengthUnit.M)
    assert np.array_equal(length.cm, np.array([100.0, np.nan]), equal_nan=True)


def test_equality_of_single_precision_values_still_tells_them_apart() -> None:
    first = units.Length(np.array([1.0], dtype=np.float32), units.LengthUnit.M)
    second = units.Length(np.array([1.0001], dtype=np.float32), units.LengthUnit.M)
    assert first != second


def test_a_linear_quantity_accepts_a_subclass_of_the_same_kind() -> None:
    class Height(units.Length):
        pass

    height = Height(np.array([2.0]), units.LengthUnit.M)
    length = units.Length(np.array([1.0]), units.LengthUnit.M)
    assert type(length + height) is units.Length
    assert type(height - length) is Height
    assert np.allclose(height / length, np.array([2.0]))


def test_a_new_quantity_needs_only_unit_definitions() -> None:
    class ForceUnit(LinearUnit):
        NEWTON = UnitDefinition("N", factor=1.0, is_prefixable=True)
        KILOGRAM_FORCE = UnitDefinition("kgf", factor=9.80665)

    class Force(LinearQuantity[ForceUnit], base_unit=ForceUnit.NEWTON):
        pass

    weight = Force(np.array([2.0]), ForceUnit.KILOGRAM_FORCE)
    assert np.allclose(weight.base_value, np.array([19.6133]))
    assert str(Force(np.array([2.0]), ForceUnit.NEWTON, units.MetricPrefix.KILO)) == (
        "[2.] kN"
    )


def test_a_unit_declared_without_a_definition_is_rejected() -> None:
    with pytest.raises(TypeError, match="UnitDefinition"):

        class _BareUnit(LinearUnit):  # pyright: ignore[reportUnusedClass]
            METER = "m"
