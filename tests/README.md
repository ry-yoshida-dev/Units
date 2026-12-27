# tests

## Overview

Pytest suite for the `units` package. The directories mirror `src/units`, so the tests of `src/units/quantity/length/` live in `quantity/length/`. Add new tests next to the mirrored path. Test modules are imported in `importlib` mode, so the same file name may appear in different directories and the directories need no `__init__.py`.

## Components

| Component | Description |
|-----------|-------------|
| [quantity](./quantity/) | Tests for each physical quantity and for arithmetic across quantities. |
| [test_prefix.py](./test_prefix.py) | Tests for the factors of `MetricPrefix`. |
| [test_types.py](./test_types.py) | Tests for the shared numeric array helpers. |

## Examples

```bash
uv run pytest
uv run pytest tests/quantity/length
```
