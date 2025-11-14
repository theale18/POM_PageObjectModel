import time
from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By

class LoginPage():
    def __init__(self, driver: Chrome):
        self.driver = driver

    selector_header_login ='//*[@id="form"]/div/div/div[1]/div/h2'
    selector_username = 'email'
    selector_password = 'password'
    selector_btn_login = '//*[@id="form"]/div/div/div[1]/div/form/button'
    selector_msg_error_credenciales = '//*[@id="form"]/div/div/div[1]/div/form/p'

    def verificar_header_login(self):
        header_login = self.driver.find_element(By.XPATH, self.selector_header_login)
        assert header_login.is_displayed()
        assert header_login.text == 'Login to your account'

    def ingresar_credentiales_login(self, email, password):
#        txt_username = self.driver.find_element(By.XPATH, self.selector_username)
        txt_username = self.driver.find_element(By.NAME, "email")
        txt_username.send_keys(email)

#        txt_password = self.driver.find_element(By.XPATH, self.selector_password)
        txt_password = self.driver.find_element(By.NAME,"password")
        txt_password.send_keys(password)

    def clickear_login(self):
        boton_login = self.driver.find_element(By.XPATH, self.selector_btn_login)
        boton_login.click()

    def verificar_msg_de_error_credenciales(self):
        msg_error = self.driver.find_element(By.XPATH, self.selector_msg_error_credenciales)
        assert msg_error.is_displayed()
        assert msg_error.text == 'Your email or password is incorrect!'

    def verificar_que_estoy_en_la_pagina(self):
        url_pagina = self.driver.current_url
        assert url_pagina.__contains__("/login")






