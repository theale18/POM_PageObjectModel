import time
from src.pageobject.HomePage import HomePage
from src.pageobject.ContactUs import ContactUs

class ContactUsTest():
    def test_contact_us(self, driver):
        home_page = HomePage(driver)
        contact_us_page = ContactUs(driver)

        home_page.navegar_home()
#   Verify that home page is visible successfully
        home_page.verificar_pagina_carga_correctamente()

        contact_us_page.clic_contact_us()
#   Verify 'GET IN TOUCH' is visible
        contact_us_page.verificar_get_in_touch()
        contact_us_page.ingresar_datos("mi nombre", "correo@hotmail.com", "asunto")
        contact_us_page.ingresar_mensaje("hola")

        contact_us_page.clic_submit()
        contact_us_page.mensaje_alerta()
#   Verify success message 'Success! Your details have been submitted successfully.' is visible
        contact_us_page.verificar_success()
        contact_us_page.clic_home()







