from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class InventoryPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    TITULO = (By.CSS_SELECTOR, "[data-test='title']")
    LINK_CARRINNHO = (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")

    def obter_titulo(self, driver):
        self.wait.until(EC.url_contains('inventory.html'))
        return self.wait.until(EC.visibility_of_element_located((self.TITULO))).text

    def adicionar_produto(self, nome_produto):
        seletor = (By.ID, f'add-to-cart-{nome_produto}')
        self.wait.until(EC.element_to_be_clickable(seletor)).click()

    def abrir_carrinho(self):
        self.driver.find_element(*self.LINK_CARRINNHO).click()

    
        