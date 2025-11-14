from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By

class TestCases():
    def __init__(self, driver: Chrome):
        self.driver = driver

    selector_test_cases = '//*[@id="form"]/div/div[1]/div/h2/b'

    def verificar_test_cases(self):
        header_test_cases = self.driver.find_element(By.XPATH, self.selector_test_cases)
        assert header_test_cases.text == 'TEST CASES'
        assert header_test_cases.is_displayed()

