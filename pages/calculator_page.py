from selenium.webdriver.common.by import By

class CalculatorPage:

    clear = (By.ID, "com.google.android.calculator:id/clr")
    brackets = (By.ID, "com.google.android.calculator:id/parens")
    modulo = (By.ID, "com.google.android.calculator:id/op_pct")
    
    divison = (By.ID, "com.google.android.calculator:id/op_div")
    multiply = (By.ID, "com.google.android.calculator:id/op_mul")
    subtract = (By.ID, "com.google.android.calculator:id/op_sub")
    
    addition = (By.ID, "com.google.android.calculator:id/op_add")
    equal = (By.ID, "com.google.android.calculator:id/eq")
    delete = (By.ID, "com.google.android.calculator:id/del")
    dec_point = (By.ID, "com.google.android.calculator:id/dec_point")

    DIGIT_0 = (By.ID, "com.google.android.calculator:id/digit_0")
    DIGIT_1 = (By.ID, "com.google.android.calculator:id/digit_1")
    DIGIT_2 = (By.ID, "com.google.android.calculator:id/digit_2")
    DIGIT_3 = (By.ID, "com.google.android.calculator:id/digit_3")

    DIGIT_4 = (By.ID, "com.google.android.calculator:id/digit_4")   
    DIGIT_5 = (By.ID, "com.google.android.calculator:id/digit_5")
    DIGIT_6 = (By.ID, "com.google.android.calculator:id/digit_6")

    DIGIT_7 = (By.ID, "com.google.android.calculator:id/digit_7")
    DIGIT_8 = (By.ID, "com.google.android.calculator:id/digit_8")
    DIGIT_9 = (By.ID, "com.google.android.calculator:id/digit_9")

    result = (By.ID, "com.google.android.calculator:id/result_final")


    def __init__(self, driver):
        self.driver = driver

    def tap_0(self):
        self.driver.find_element(*self.DIGIT_0).click()    

    def tap_1(self):
        self.driver.find_element(*self.DIGIT_1).click()    

    def tap_2(self):
        self.driver.find_element(*self.DIGIT_2).click()  

    def tap_3(self):
        self.driver.find_element(*self.DIGIT_3).click() 

    def tap_4(self):
        self.driver.find_element(*self.DIGIT_4).click()

    def tap_5(self):
        self.driver.find_element(*self.DIGIT_5).click()

    def tap_6(self):
        self.driver.find_element(*self.DIGIT_6).click()

    def tap_7(self):
        self.driver.find_element(*self.DIGIT_7).click()

    def tap_8(self):
        self.driver.find_element(*self.DIGIT_8).click()

    def tap_9(self):
        self.driver.find_element(*self.DIGIT_9).click()                             

    def click_clear(self):
        self.driver.find_element(*self.clear).click()

    def click_bracket(self):
        self.driver.find_element(*self.brackets).click()

    def click_addition(self):
        self.driver.find_element(*self.addition).click()

    def click_division(self):
        self.driver.find_element(*self.divison).click()

    def click_subtract(self):
        self.driver.find_element(*self.subtract).click()

    def click_multiply(self):
        self.driver.find_element(*self.multiply).click()  

    def click_modulo(self):
        self.driver.find_element(*self.modulo).click()

    def click_decimal_point(self):
        self.driver.find_element(*self.dec_point).click()

    def click_delete_back(self):
        self.driver.find_element(*self.delete).click()    

    def click_equal(self):
        self.driver.find_element(*self.equal).click()    

    def get_result(self):
        return self.driver.find_element(*self.result).text
