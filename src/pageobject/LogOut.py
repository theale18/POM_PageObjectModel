import time
from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By

class LogOut():
    def __init__(self, driver: Chrome):
        self.driver = driver

    selector_boton_log_out = '//*[@id="header"]/div/div/div/div[2]/div/ul/li[4]/a'

    def clic_logout(self):
        boton_logout = self.driver.find_element(By.XPATH, self.selector_boton_log_out)
        boton_logout.click()



