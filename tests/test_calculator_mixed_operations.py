import pytest
from utils.driver_factory import get_driver
from pages.calculator_page import CalculatorPage


def test_mixed_operations_precedence(driver):
    calc = CalculatorPage(driver)

    calc.click_clear()
    calc.tap_2()
    calc.click_addition()
    calc.tap_3()
    calc.click_multiply()
    calc.tap_4()
    calc.click_equal()

    result = calc.get_result()
    assert int(result) == 14      


def test_brackets_change_precedence(driver):
    calc = CalculatorPage(driver)

    calc.click_clear()
    calc.click_bracket()     
    calc.tap_2()
    calc.click_addition()
    calc.tap_3()
    calc.click_bracket()     
    calc.click_multiply()
    calc.tap_4()
    calc.click_equal()

    result = calc.get_result()
    assert int(result) == 20    

def test_negative_decimal_multiplication(driver):
    calc = CalculatorPage(driver)

    calc.click_clear()
    calc.click_subtract()        
    calc.tap_2()
    calc.click_decimal_point()
    calc.tap_5()
    calc.click_multiply()
    calc.tap_4()
    calc.click_equal()

    temp = calc.get_result()
    value = float(temp.replace('−', '-'))
    assert value == -10.0        


def test_division_decimal_result(driver):
    calc = CalculatorPage(driver)

    calc.click_clear()
    calc.tap_7()
    calc.click_division()
    calc.tap_2()
    calc.click_equal()

    result = calc.get_result()
    assert float(result) == 3.5  


def test_modulo_operation(driver):
    calc = CalculatorPage(driver)

    calc.click_clear()
    calc.tap_1()
    calc.tap_0()
    calc.click_modulo()
    calc.tap_3()
    calc.click_equal()

    result = calc.get_result()
    assert float(result) == 0.3   


def test_chained_operations_using_previous_result(driver):
    calc = CalculatorPage(driver)

    calc.click_clear()
    calc.tap_5()
    calc.click_addition()
    calc.tap_5()
    calc.click_equal()

    calc.click_addition()
    calc.tap_2()
    calc.click_equal()

    result = calc.get_result()
    assert int(result) == 12    
