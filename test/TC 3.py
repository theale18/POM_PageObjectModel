import time
from src.pageobject.LoginPage import LoginPage
from src.pageobject.HomePage import HomePage

class IncorrectLoginTest():
    def test_incorrect_login(self, driver):
        home_page = HomePage(driver)
        login_page = LoginPage(driver)
        time.sleep(0)

        home_page.navegar_home()
        home_page.verificar_pagina_carga_correctamente()
        home_page.click_on_sign_up()

        login_page.verificar_header_login()
        login_page.ingresar_credentiales_login("uitjob.01@gmail.com", "00000")
        login_page.clickear_login()

        login_page.verificar_msg_de_error_credenciales()
