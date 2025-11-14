import time
from src.pageobject.DeleteAccount import DeleteAccount
from src.pageobject.HomePage import HomePage
from src.pageobject.SignUpPage import SignUpPage
from src.pageobject.ExistingEmail import ExistingEmail

class ExistingEmailTest():

    def test_existing_email(self, driver):
        home_page = HomePage(driver)
        signup_page = SignUpPage(driver)
        existing_page = ExistingEmail(driver)
        time.sleep(0)

        home_page.navegar_home()
        home_page.verificar_pagina_carga_correctamente()
        home_page.click_on_sign_up()

        signup_page.verificar_user_signup()
        signup_page.nuevo_user_signup("Mr", "uitjob.01@gmail.com")
        signup_page.clic_signup()

        existing_page.verificar_email_existente()

