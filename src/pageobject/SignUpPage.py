import time
from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By

class SignUpPage():
    def __init__(self, driver: Chrome):
        self.driver = driver

    selector_header_signup = '//*[@id="form"]/div/div/div[3]/div/h2'
    selector_boton_signup = '//*[@id="form"]/div/div/div[3]/div/form/button'
    selector_header_enter_account = '//*[@id="form"]/div/div/div/div/h2/b'
    selector_boton_create_account = '//*[@id="form"]/div/div/div/div/form/button'
    selector_header_account_created = '//*[@id="form"]/div/div/div/h2/b'
    selector_boton_continue = '//*[@id="form"]/div/div/div/div/a'

    def verificar_user_signup(self):
        time.sleep(1)
        header_signup = self.driver.find_element(By.XPATH, self.selector_header_signup)
        assert header_signup.is_displayed()
        assert header_signup.text == 'New User Signup!'

    def nuevo_user_signup(self, nombre, correo):
        txt_name = self.driver.find_element(By.CSS_SELECTOR, '[data-qa="signup-name"]')
        txt_name.send_keys(nombre)

        txt_email = self.driver.find_element(By.CSS_SELECTOR, '[data-qa="signup-email"]')
        txt_email.send_keys(correo)

    def clic_signup(self):
        boton_signup = self.driver.find_element(By.XPATH, self.selector_boton_signup)
        boton_signup.click()

    def verificar_enter_account(self):
        header_enter_account = self.driver.find_element(By.XPATH, self.selector_header_enter_account)
        assert header_enter_account.is_displayed()
        assert header_enter_account.text == 'ENTER ACCOUNT INFORMATION'
        time.sleep(3)

    def llenar_enter_account(self, titulo, password, birth_day, birth_month, birth_year):
        if titulo.lower() == 'mr':
            self.driver.find_element(By.ID, 'id_gender1').click()
        else:
            self.driver.find_element(By.ID, 'id_gender2').click()

        txt_password = self.driver.find_element(By.ID, 'password')
        txt_password.send_keys(password)

        txt_d = self.driver.find_element(By.ID, 'days')
        txt_d.send_keys(birth_day)

        txt_m = self.driver.find_element(By.ID, 'months')
        txt_m.send_keys(birth_month)

        txt_y = self.driver.find_element(By.ID, 'years')
        txt_y.send_keys(birth_year)

        self.driver.find_element(By.ID, 'newsletter').click()
        self.driver.find_element(By.ID, 'optin').click()

    def llenar_address_information(self, first_name, last_name, company, address1, address2, country, state, city,
                                     zipcode, mobile_number):
        self.driver.find_element(By.ID, 'first_name').send_keys(first_name)
        self.driver.find_element(By.ID, 'last_name').send_keys(last_name)
        self.driver.find_element(By.ID, 'company').send_keys(company)
        self.driver.find_element(By.ID, 'address1').send_keys(address1)
        self.driver.find_element(By.ID, 'address2').send_keys(address2)
        self.driver.find_element(By.ID, 'country').send_keys(country)
        self.driver.find_element(By.ID, 'state').send_keys(state)
        self.driver.find_element(By.ID, 'city').send_keys(city)
        self.driver.find_element(By.ID, 'zipcode').send_keys(zipcode)
        self.driver.find_element(By.ID, 'mobile_number').send_keys(mobile_number)

    def click_create_account(self):
        boton_create_account = self.driver.find_element(By.XPATH, self.selector_boton_create_account)
        boton_create_account.click()

    def verificar_account_created(self):
        header_account_created = self.driver.find_element(By.XPATH, self.selector_header_account_created)
        assert header_account_created.is_displayed()
        assert header_account_created.text == 'ACCOUNT CREATED!'

    def clic_continue(self):
        boton_continue = self.driver.find_element(By.XPATH, self.selector_boton_continue)
        boton_continue.click()







