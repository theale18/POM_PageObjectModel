import time
from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By

class ExistingEmail():
    def __init__(self, driver: Chrome):
        self.driver = driver

    selector_email_exist = '//*[@id="form"]/div/div/div[3]/div/form/p'

    def verificar_email_existente(self):
        texto_email_exist = self.driver.find_element(By.XPATH, self.selector_email_exist)
        assert texto_email_exist.is_displayed()
        assert texto_email_exist.text == 'Email Address already exist!'
