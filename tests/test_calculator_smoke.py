import pytest
from utils.driver_factory import get_driver
from pages.calculator_page import CalculatorPage

def test_addition_two_numbers(driver):
    calc = CalculatorPage(driver)

    calc.tap_1()
    calc.click_addition()
    calc.tap_2()
    calc.click_equal()

    result = calc.get_result()
    assert int(result) == 3

def test_addition_three_numbers(driver):
    calc = CalculatorPage(driver)

    calc.click_clear()
    calc.tap_9()
    calc.click_addition()
    
    calc.tap_1()
    calc.click_addition()
    calc.tap_2()

    calc.click_equal()
    assert int(calc.get_result()) == 12

def test_negative_numbers_addition(driver):
    calc = CalculatorPage(driver)

    calc.click_clear()
    calc.click_subtract()
    calc.tap_1()

    calc.click_subtract()
    calc.tap_8()

    calc.click_equal()
    temp = calc.get_result()
    assert int(temp.replace('−', '-').replace('-', '-')) == -9

def test_decimal_numbers_addition(driver):
    calc = CalculatorPage(driver)

    calc.click_clear()
    calc.tap_3()
    calc.click_decimal_point()

    calc.tap_6()
    calc.click_addition()

    calc.tap_9()
    calc.click_decimal_point()
    calc.tap_3()
    calc.click_equal()
    assert float(calc.get_result()) == 12.9

def test_addtion_equations(driver):
    calc = CalculatorPage(driver)

    calc.click_clear()
    calc.click_bracket()
    calc.tap_6()
    calc.click_addition()

    calc.click_bracket()
    calc.tap_3()
    calc.tap_9()
    calc.click_subtract()

    calc.tap_7()
    calc.click_bracket()
    calc.click_bracket()

    calc.click_equal()
    assert int(calc.get_result()) == 38 


