import time
from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By

class HomePage():

    def __init__(self, driver: Chrome):
        self.driver = driver

    selector_btn_sign_up = '//*[@id="header"]/div/div/div/div[2]/div/ul/li[4]/a'
    selector_banner = '//*[@id="header"]/div/div/div/div[1]/div/a/img'
    selector_label_logged = '//*[@id="header"]/div/div/div/div[2]/div/ul/li[10]/a'
    selector_btn_delete_account = '//*[@id="header"]/div/div/div/div[2]/div/ul/li[5]/a'
    selector_test_cases = '//*[@id="header"]/div/div/div/div[2]/div/ul/li[5]/a'

    def navegar_home(self):
        self.driver.get('https://automationexercise.com/')
        self.driver.maximize_window()

    def verificar_pagina_carga_correctamente(self):
        banner = self.driver.find_element(By.XPATH, self.selector_banner)
        assert self.driver.title == 'Automation Exercise'
        assert banner.is_displayed()

    def click_on_sign_up(self):
        btn_sign_up = self.driver.find_element(By.XPATH, self.selector_btn_sign_up)
        btn_sign_up.click()

    def verificar_label_logueado(self, nombre):
        time.sleep(1)
        label_logged = self.driver.find_element(By.XPATH, self.selector_label_logged)
        assert label_logged.text == f'Logged in as {nombre}'

    def click_en_delete_account(self):
        btn_delete_account = self.driver.find_element(By.XPATH, self.selector_btn_delete_account)
        btn_delete_account.click()

    def clic_products(self):
        self.driver.find_element(By.XPATH, '//*[@id="header"]/div/div/div/div[2]/div/ul/li[2]/a').click()

    def clic_en_test_cases(self):
        link_test_cases = self.driver.find_element(By.XPATH, self.selector_test_cases)
        link_test_cases.click()

    def verificar_pagina(self, pagina):
        url_pagina = self.driver.current_url
        assert url_pagina.__contains__(pagina)

