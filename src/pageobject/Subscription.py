import time
from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By

class Subscription():

    def __init__(self, driver: Chrome):
        self.driver = driver

    selector_susbscription = '//*[@id="footer"]/div[1]/div/div/div[2]/div/h2'
    selector_boton_subscription = '//*[@id="subscribe"]/i'
    msj_successfully_subscribed = '//*[@id="success-subscribe"]/div'

    def verificar_suscripcion(self):
        abajo_suscripcion = self.driver.find_element(By.XPATH, self.selector_susbscription)
        assert abajo_suscripcion.text == 'SUBSCRIPTION'
        assert abajo_suscripcion.is_displayed()

    def ingresar_email(self, ingresar_email):
        txt_email = self.driver.find_element(By.ID, "subscribe_email")
        txt_email.send_keys(ingresar_email)

    def clic_suscribirse(self):
        boton_subscription = self.driver.find_element(By.XPATH, self.selector_boton_subscription)
        boton_subscription.click()

    def verificar_subscription(self):
        mensaje_suscripcion = self.driver.find_element(By.XPATH, self.msj_successfully_subscribed)
        assert mensaje_suscripcion.text == "You have been successfully subscribed!"
        assert mensaje_suscripcion.is_displayed()

