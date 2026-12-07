import math

from tempconverter.converter import celsius_to_fahrenheit, fahrenheit_to_celsius


def test_fahrenheit_to_celsius_ponto_de_ebulicao():
    assert math.isclose(fahrenheit_to_celsius(212), 100.0, abs_tol=1e-4)


def test_fahrenheit_to_celsius_ponto_de_congelamento():
    assert math.isclose(fahrenheit_to_celsius(32), 0.0, abs_tol=1e-4)


def test_celsius_to_fahrenheit_ponto_de_ebulicao():
    assert math.isclose(celsius_to_fahrenheit(100), 212.0, abs_tol=1e-4)


def test_celsius_to_fahrenheit_ponto_de_congelamento():
    assert math.isclose(celsius_to_fahrenheit(0), 32.0, abs_tol=1e-4)
