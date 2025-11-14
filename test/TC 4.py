import time
from src.pageobject.HomePage import HomePage
from src.pageobject.LoginPage import LoginPage
from src.pageobject.LogOut import LogOut


class LogOutTest():
    def test_logout(self, driver):
        home_page = HomePage(driver)
        login_page = LoginPage(driver)
        logout_page = LogOut(driver)
        time.sleep(0)

        home_page.navegar_home()
        home_page.verificar_pagina_carga_correctamente()
        home_page.click_on_sign_up()

        login_page.verificar_header_login()
        login_page.ingresar_credentiales_login("uitjob.01@gmail.com", "0000")
        login_page.clickear_login()

        home_page.verificar_label_logueado("Mr")
        logout_page.clic_logout()

        login_page.verificar_header_login()








