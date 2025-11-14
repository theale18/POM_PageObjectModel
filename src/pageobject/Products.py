from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By

class ProductPage():
    def __init__(self, driver: Chrome):
        self.driver = driver


    selector_item_list = '/html/body/section[2]/div/div/div[2]/div/h2'
    selector_link_product = '/html/body/section[2]/div/div/div[2]/div/div[2]/div/div[2]/ul/li/a'
    selector_info_product = '/html/body/section/div/div/div[2]/div[2]/div[2]/div'

    selector_all_products = '/html/body/section[2]/div/div/div[2]/div/h2'
    selector_search_products = '/html/body/section[2]/div/div/div[2]/div/h2'
    selector_lista_producto_buscado = '/html/body/section[2]/div/div/div[2]/div'


    def verificar_lista_productos(self):
        lista_productos = self.driver.find_element(By.XPATH, self.selector_item_list)
        assert lista_productos.text == 'ALL PRODUCTS'
        assert lista_productos.is_displayed()

    def clic_producto(self):
        link_product = self.driver.find_element(By.XPATH, self.selector_link_product)
        link_product.click()

    def verificar_detalle_producto(self):
        detalles_producto = self.driver.find_element(By.XPATH, self.selector_item_list)
        assert detalles_producto.text == 'Blue Top'
        assert detalles_producto.is_displayed()

        assert detalles_producto.is_displayed()
        assert detalles_producto.text == 'Category: Women > Tops'

        assert detalles_producto.is_displayed()
        assert detalles_producto.text == 'Rs. 500'

        assert detalles_producto.is_displayed()
        assert detalles_producto.text == 'Availability: In Stock'

        assert detalles_producto.is_displayed()
        assert detalles_producto.text == 'Condition: New'

        assert detalles_producto.is_displayed()
        assert detalles_producto.text == 'Brand: Polo'

        #assert self.driver.find_element(By.XPATH, '//h2[@class="product-name"]').is_displayed()
        #assert self.driver.find_element(By.XPATH, '//p[text()="Category:"]').is_displayed()
        #assert self.driver.find_element(By.XPATH, '//span[text()="Rs."]').is_displayed()
        #assert self.driver.find_element(By.XPATH, '//b[text()="Availability:"]').is_displayed()
        #assert self.driver.find_element(By.XPATH, '//b[text()="Condition:"]').is_displayed()
        #assert self.driver.find_element(By.XPATH, '//b[text()="Brand:"]').is_displayed()







#-----------------------------TEST CASE 9

    def verificar_all_products_visible(self):
        all_products = self.driver.find_element(By.XPATH, self.selector_all_products)
        assert all_products.is_displayed()
        assert all_products.text == 'ALL PRODUCTS'

    def buscar_producto(self, product_name):
        search_input = self.driver.find_element(By.ID, 'search_product')
        search_input.send_keys(product_name)
        self.driver.find_element(By.ID, "submit_search").click()

    def verificar_resultado_busqueda_visible(self):
        search_products = self.driver.find_element(By.XPATH, self.selector_search_products)
        assert search_products.text == 'SEARCHED PRODUCTS'
        assert search_products.is_displayed()

    def verificar_productos_relacionados_visible(self):
        producto_elegido = self.driver.find_elements(By.XPATH, self.selector_lista_producto_buscado)
        assert len(producto_elegido) > 0
        for i in producto_elegido:
            assert i.is_displayed()
