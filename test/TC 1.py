import time
from src.pageobject.DeleteAccount import DeleteAccount
from src.pageobject.HomePage import HomePage
from src.pageobject.SignUpPage import SignUpPage

class RegisterUserTest():

    def test_register_user(self, driver):
        home_page = HomePage(driver)
        signup_page = SignUpPage(driver)
        delete_account_page = DeleteAccount(driver)
        time.sleep(0)

        home_page.navegar_home()
#   Verify that home page is visible successfully
        home_page.verificar_pagina_carga_correctamente()
        home_page.click_on_sign_up()

#   Verify 'New User Signup!' is visible
        signup_page.verificar_user_signup()
        signup_page.nuevo_user_signup("Mr", "uitjob.01@gmail.com")
        signup_page.clic_signup()

#   Verify that 'ENTER ACCOUNT INFORMATION' is visible
        signup_page.verificar_enter_account()
        signup_page.llenar_enter_account("nombre", "0000", "1", "1", "2001")
        signup_page.llenar_address_information("first", "last", "comp", "ad1", "ad2", "Canada", "ciudad", "codigo", "1600", "1122223333")

        signup_page.click_create_account()
#   Verify that 'ACCOUNT CREATED!' is visible
        signup_page.verificar_account_created()
        signup_page.clic_continue()
#   Verify that 'Logged in as username' is visible
        home_page.verificar_label_logueado("Mr")

        #delete_account_page.clic_delete_account()
#   Verify that 'ACCOUNT DELETED!' is visible and click 'Continue' button
        #delete_account_page.verificar_texto_de_eliminacion()
        #delete_account_page.clic_continue()