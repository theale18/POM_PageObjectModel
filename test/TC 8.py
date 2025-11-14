import time
from src.pageobject.HomePage import HomePage
from src.pageobject.Products import ProductPage

class VerifyProductsTest():
    def test_verify_all_products(self, driver):
        home_page = HomePage(driver)
        product_page = ProductPage(driver)
        time.sleep(0)

        home_page.navegar_home()
#   Verify that home page is visible successfully
        home_page.verificar_pagina_carga_correctamente()
        home_page.clic_products()

        home_page.verificar_pagina("/products")
        product_page.verificar_lista_productos()
        product_page.clic_producto()
        product_page.verificar_detalle_producto()



