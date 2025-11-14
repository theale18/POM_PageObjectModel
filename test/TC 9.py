import time
from src.pageobject.HomePage import HomePage
from src.pageobject.Products import ProductPage

class ProductTest():
    def test_search_product(self, driver):
        home_page = HomePage(driver)
        products_page = ProductPage(driver)
        time.sleep(0)

        home_page.navegar_home()
#   Verify that home page is visible successfully
        home_page.verificar_pagina_carga_correctamente()
        home_page.clic_products()
#   Verify user is navigated to ALL PRODUCTS page successfully
        home_page.verificar_pagina("/products")

        products_page.buscar_producto("dress")
#   Verify 'SEARCHED PRODUCTS' is visible
        products_page.verificar_resultado_busqueda_visible()

#   Verify all the products related to search are visible
        products_page.verificar_productos_relacionados_visible()





