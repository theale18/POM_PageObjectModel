import time
from src.pageobject.HomePage import HomePage
from src.pageobject.Subscription import Subscription

class VerifySubscriptionTest():
    def test_verify_subscription(self, driver):
        home_page = HomePage(driver)
        subscription_page = Subscription(driver)
        time.sleep(0)

        home_page.navegar_home()
#   Verify that home page is visible successfully
        home_page.verificar_pagina_carga_correctamente()

        subscription_page.verificar_subscription()
        subscription_page.ingresar_email("uitjob.01@gmail.com")
        subscription_page.clic_suscribirse()
        subscription_page.verificar_subscription()



