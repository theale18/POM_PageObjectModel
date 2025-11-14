import time
from src.pageobject.HomePage import HomePage
from src.pageobject.TestCases import TestCases

class TestCasesTest():
    def test_buscar_cases(self, driver):
        home_page = HomePage(driver)
        test_page = TestCases(driver)
        time.sleep(00)
        
        home_page.navegar_home()
#   Verify that home page is visible successfully
        home_page.verificar_pagina_carga_correctamente()
        home_page.clic_en_test_cases()

#   Verify user is navigated to test cases page successfully
        test_page.verificar_test_cases()
        time.sleep(3)


