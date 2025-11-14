from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By

class DeleteAccount():
    def __init__(self, driver: Chrome):
        self.driver = driver

    selector_header_account_deleted = '//*[@id="form"]/div/div/div/h2/b'
    selector_link_delete_account = '//*[@id="header"]/div/div/div/div[2]/div/ul/li[5]/a'
    selector_link_continue = '//*[@id="form"]/div/div/div/div/a'

    def clic_delete_account(self):
        boton_delete_account = self.driver.find_element(By.XPATH, self.selector_link_delete_account)
        boton_delete_account.click()

    def verificar_texto_de_eliminacion(self):
        header_eliminado = self.driver.find_element(By.XPATH, self.selector_header_account_deleted)
        assert header_eliminado.text == "ACCOUNT DELETED!"

    def clic_continue(self):
        boton_continue = self.driver.find_element(By.XPATH, self.selector_link_continue)
        boton_continue.click()