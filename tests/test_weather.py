"""Starter tests for the weather module.

These tests deliberately cover only ordinary examples. They show how pytest works,
but they are not a sufficient test suite for the specification in SPECIFICATION.md.
"""

import pytest

from weather import (
    average_temperature,
    filter_by_temperature,
    hottest_measurement,
    parse_measurement,
    parse_time,
)


def test_parse_time_regular_time():
    assert parse_time("14:21") == 861



def test_parse_measurement_regular_line():
    assert parse_measurement("Köln;14:21;21.7") == ("Köln", 861, 21.7)


def test_filter_by_temperature_regular_values():
    measurements = [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 18.5),
        ("Bonn", 900, 25.0),
    ]

    assert filter_by_temperature(measurements, 15.0, 20.0) == [
        ("Düsseldorf", 720, 18.5)
    ]


# def test_average_temperature_regular_values():
#     measurements = [
#         (700, 600, 10.0),
#         ("Köln", 720, 20.0),
#     ]
#     with pytest.raises(ValueError):
#         assert average_temperature(measurements, "Köln n")


def test_hottest_measurement_with_unique_maximum():
    measurements = [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 25.0),
        ("Bonn", 900, 20.0),
    ]

    assert hottest_measurement(measurements) == ("Düsseldorf", 720, 25.0)

# -----------------------------------------------------------------------------------------------------------------------------------------

def test_parse_time_24():
    with pytest.raises(ValueError):
        parse_time("24:00")

def test_parse_time_60():
    with pytest.raises(ValueError):
        parse_time("00:60")

def test_parse_time_fuehrende_nullen_optional():
    assert parse_time("9:05") == 545
    assert parse_time("09:05") == 545
    assert parse_time("9:5") == 545

def test_parse_time_numbers():
    with pytest.raises(ValueError):
        parse_time("a4:56")

# -----------------------------------------------------------------------------------------------------------------------------------------
  
def test_parse_measurement_leerzeichen_entfernt():
    assert parse_measurement("  Düsseldorf  ;  12:12  ;  21.2  ") == ("Düsseldorf", 732, 21.2)

def test_parse_measurement_drei_parts():
    with pytest.raises(ValueError):
        parse_measurement("Kölle;12:12;23.7;24")

def test_parse_measurement_stadt_leer():
    with pytest.raises(ValueError):
        parse_measurement("   ;12:12;21.2")

def test_parse_measurement_60():
    with pytest.raises(ValueError):
        parse_measurement("DüssiDorfi;00:60;24.2")

def test_parse_measurement_24():
    with pytest.raises(ValueError):
        parse_measurement("DüssiDorfi;24:00;24.2")        

def test_parse_measurement_temperatur_float():
    assert parse_measurement("Köln;12:00;-5.5") == ("Köln", 720, -5.5)

def test_parse_measurement_weird_temperatur():
    with pytest.raises(ValueError):
        parse_measurement("Köln;12:34;21:72")

def test_parse_measurement_extreme_temperatur():
    assert parse_measurement("Köln;12:00;999.0") == ("Köln", 720, 999.0)

# -----------------------------------------------------------------------------------------------------------------------------------------

def test_filter_lower_groesser_upper():
    messungen = [("Köln", 600, 18.0)]
    with pytest.raises(ValueError):
        filter_by_temperature(messungen, 20.0, 15.0)