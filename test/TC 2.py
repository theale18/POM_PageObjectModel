import time
from src.pageobject.LoginPage import LoginPage
from src.pageobject.DeleteAccount import DeleteAccount
from src.pageobject.HomePage import HomePage
from src.pageobject.SignUpPage import SignUpPage

class CorrectLoginTest():
    def test_correct_login(self, driver):
        home_page = HomePage(driver)
        login_page = LoginPage(driver)
        signup_page = SignUpPage(driver)
        delete_account_page = DeleteAccount(driver)
        time.sleep(0)

        home_page.navegar_home()
        home_page.verificar_pagina_carga_correctamente()
        home_page.click_on_sign_up()

        login_page.verificar_header_login()
        login_page.ingresar_credentiales_login("uitjob.01@gmail.com", "0000")
        login_page.clickear_login()

        signup_page.clic_continue()
#   Verify that 'Logged in as username' is visible
        home_page.verificar_label_logueado("Mr")

        #delete_account_page.clic_delete_account()
        #delete_account_page.verificar_texto_de_eliminacion()

