# quantity

## Overview

The physical quantities of the package. The base classes shared by every quantity live at this level, and each sub-directory holds a container class for values and an enum of its units. Quantities can be combined across sub-directories, such as `Length * Length` giving an `Area` and `Length / Time` giving a `Speed`. See [docs/quantities.md](../../../docs/quantities.md) for the supported arithmetic between quantities.

## Components

| Component | Description |
|-----------|-------------|
| [unit_definition.py](./unit_definition.py) | Definition of one unit: its symbol, factor, offset and whether and how it takes a prefix. |
| [unit.py](./unit.py) | Base enum for units declared by their definitions, with prefix validation, symbols and conversion to and from the base unit. |
| [linear_unit.py](./linear_unit.py) | Base enum for units that differ from the base unit only by a factor. |
| [quantity.py](./quantity.py) | Base container for values with a unit and a prefix, with validation, conversion and equality. |
| [linear_quantity.py](./linear_quantity.py) | Base container for quantities that can also be added, subtracted and multiplied by a scalar. |
| [length](./length/) | Length values, given as a unit and an SI prefix, and length unit conversion. |
| [area](./area/) | Area values, given as a unit and an SI prefix, and area unit conversion. |
| [volume](./volume/) | Volume values, given as a unit and an SI prefix, and volume unit conversion. |
| [angle](./angle/) | Angle values, angle unit conversion, and trigonometric operations. |
| [time](./time/) | Durations, given as a unit and an SI prefix, and time unit conversion. |
| [speed](./speed/) | Speed values and speed unit conversion. |
| [mass](./mass/) | Mass values, given as a unit and an SI prefix, and mass unit conversion. |
| [temperature](./temperature/) | Absolute temperatures and temperature unit conversion. |
| [frequency](./frequency/) | Frequency values, given as a unit and an SI prefix, and frequency unit conversion. |
| [pressure](./pressure/) | Pressure values, given as a unit and an SI prefix, and pressure unit conversion. |
| [sound_pressure_level](./sound_pressure_level/) | Sound pressure levels in decibels and their conversion to and from pressure. |

## Examples

A new quantity needs an enum of unit definitions and a container class:

```python
import numpy as np

from units.quantity import LinearQuantity, LinearUnit, UnitDefinition


class ForceUnit(LinearUnit):
    NEWTON = UnitDefinition("N", factor=1.0, is_prefixable=True)
    KILOGRAM_FORCE = UnitDefinition("kgf", factor=9.80665)


class Force(LinearQuantity[ForceUnit], base_unit=ForceUnit.NEWTON):
    """Container class for forces."""


weight = Force(value=np.array([2.0]), unit=ForceUnit.KILOGRAM_FORCE)
print(weight.in_unit(ForceUnit.NEWTON))  # [19.6133]
```
