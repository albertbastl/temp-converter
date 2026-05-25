"""Unit tests for the pure conversion logic."""

import pytest

from temp_converter.converter import Scale, TemperatureError, convert


@pytest.mark.parametrize(
    "value,source,target,expected",
    [
        (0.0, Scale.CELSIUS, Scale.FAHRENHEIT, 32.0),
        (100.0, Scale.CELSIUS, Scale.FAHRENHEIT, 212.0),
        (32.0, Scale.FAHRENHEIT, Scale.CELSIUS, 0.0),
        (0.0, Scale.CELSIUS, Scale.KELVIN, 273.15),
        (273.15, Scale.KELVIN, Scale.CELSIUS, 0.0),
        (212.0, Scale.FAHRENHEIT, Scale.KELVIN, 373.15),
        (25.0, Scale.CELSIUS, Scale.CELSIUS, 25.0),  # identity
    ],
)
def test_convert_known_values(value: float, source: Scale, target: Scale, expected: float) -> None:
    assert convert(value, source, target) == pytest.approx(expected)


def test_round_trip_is_stable() -> None:
    """Converting C -> F -> C should return the original value."""
    original = 37.0
    f = convert(original, Scale.CELSIUS, Scale.FAHRENHEIT)
    back = convert(f, Scale.FAHRENHEIT, Scale.CELSIUS)
    assert back == pytest.approx(original)


@pytest.mark.parametrize(
    "value,scale",
    [
        (-300.0, Scale.CELSIUS),
        (-500.0, Scale.FAHRENHEIT),
        (-1.0, Scale.KELVIN),
    ],
)
def test_below_absolute_zero_raises(value: float, scale: Scale) -> None:
    with pytest.raises(TemperatureError, match="absolute zero"):
        convert(value, scale, Scale.CELSIUS)
