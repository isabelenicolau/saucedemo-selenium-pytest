from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    TITULO = (By.CSS_SELECTOR, "[data-test='title']")
    BOTAO_CHECKOUT = (By.ID, 'checkout')

    def obter_titulo(self):
        self.wait.until(EC.url_contains('cart.html'))
        return self.wait.until(EC.visibility_of_element_located(self.TITULO)).text

    def ir_para_checkout(self):
        self.wait.until(EC.element_to_be_clickable(self.BOTAO_CHECKOUT)).click()
        