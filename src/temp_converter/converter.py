"""Pure temperature-conversion logic.

All functions here are side-effect-free: no I/O, no logging, no globals.
That keeps them trivial to unit-test. The CLI layer (cli.py) is the only
place that touches the outside world.
"""

from __future__ import annotations

from enum import StrEnum

# Absolute zero in each scale — the physical floor below which a temperature
# cannot exist. Used to reject nonsensical input loudly rather than silently
# returning a wrong number.
ABSOLUTE_ZERO_C = -273.15
ABSOLUTE_ZERO_F = -459.67
ABSOLUTE_ZERO_K = 0.0


class Scale(StrEnum):
    """The temperature scales this tool understands."""

    CELSIUS = "C"
    FAHRENHEIT = "F"
    KELVIN = "K"


class TemperatureError(ValueError):
    """Raised when a temperature is physically impossible (below absolute zero)."""


def _check_above_absolute_zero(value: float, scale: Scale) -> None:
    """Fail early if a value sits below absolute zero for its scale."""
    floors = {
        Scale.CELSIUS: ABSOLUTE_ZERO_C,
        Scale.FAHRENHEIT: ABSOLUTE_ZERO_F,
        Scale.KELVIN: ABSOLUTE_ZERO_K,
    }
    floor = floors[scale]
    if value < floor:
        raise TemperatureError(
            f"{value}°{scale.value} is below absolute zero ({floor}°{scale.value})."
        )


def _to_celsius(value: float, scale: Scale) -> float:
    """Convert any scale to Celsius (the internal pivot)."""
    if scale is Scale.CELSIUS:
        return value
    if scale is Scale.FAHRENHEIT:
        return (value - 32.0) * 5.0 / 9.0
    return value - 273.15  # Kelvin


def _from_celsius(value_c: float, scale: Scale) -> float:
    """Convert Celsius to any target scale."""
    if scale is Scale.CELSIUS:
        return value_c
    if scale is Scale.FAHRENHEIT:
        return value_c * 9.0 / 5.0 + 32.0
    return value_c + 273.15  # Kelvin


def convert(value: float, source: Scale, target: Scale) -> float:
    """Convert a temperature from one scale to another.

    Args:
        value: The numeric temperature to convert.
        source: The scale `value` is currently in.
        target: The scale to convert into.

    Returns:
        The temperature expressed in the target scale.

    Raises:
        TemperatureError: If `value` is below absolute zero for `source`.
    """
    _check_above_absolute_zero(value, source)
    return _from_celsius(_to_celsius(value, source), target)
