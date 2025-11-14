import time
from selenium.webdriver import Chrome

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.alert import Alert

class ContactUs():
    def __init__(self, driver: Chrome):
        self.driver = driver

    selector_contact_us = '//*[@id="header"]/div/div/div/div[2]/div/ul/li[8]/a'
    selector_get_in_touch = '//*[@id="contact-page"]/div[2]/div[1]/div/h2'
    selector_name = '//*[@id="contact-us-form"]/div[1]/input'
    selector_email = '//*[@id="contact-us-form"]/div[2]/input'
    selector_subject = '//*[@id="contact-us-form"]/div[3]/input'
    selector_message = '//*[@id="message"]'
    selector_submit = '//*[@id="contact-us-form"]/div[6]/input'
    selector_success = '//*[@id="contact-page"]/div[2]/div[1]/div/div[2]'
    selector_home = '//*[@id="form-section"]/a/span'

    def clic_contact_us(self):
        link_contact_us = self.driver.find_element(By.XPATH, self.selector_contact_us)
        link_contact_us.click()
    def verificar_get_in_touch(self):
        header_get_in_touch = self.driver.find_element(By.XPATH, self.selector_get_in_touch)
        assert header_get_in_touch.is_displayed()
        assert header_get_in_touch.text == 'GET IN TOUCH'
    def ingresar_datos(self, name, email, subject):
        time.sleep(1)
        txt_name = self.driver.find_element(By.NAME, "name")
        txt_name.send_keys(name)
        txt_email = self.driver.find_element(By.NAME, "email")
        txt_email.send_keys(email)
        txt_subject = self.driver.find_element(By.NAME, "subject")
        txt_subject.send_keys(subject)

    def ingresar_mensaje(self, message):
        txt_message = self.driver.find_element(By.NAME, "message")
        txt_message.send_keys(message)

    def clic_submit(self):
        boton_submit = self.driver.find_element(By.XPATH, self.selector_submit)
        boton_submit.click()

    def mensaje_alerta(self):
        alert = WebDriverWait(self.driver, 10).until(EC.alert_is_present())
        alert.accept()

    def verificar_success(self):
        texto_success = self.driver.find_element(By.XPATH, self.selector_success)
        assert texto_success.is_displayed()
        assert texto_success.text == 'Success! Your details have been submitted successfully.'

    def clic_home(self):
        boton_home = self.driver.find_element(By.XPATH, self.selector_home)
        boton_home.click()
