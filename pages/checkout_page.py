from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(
            driver,
            10,
            ignored_exceptions=(NoSuchElementException, StaleElementReferenceException),
        )

    TITULO = (By.CSS_SELECTOR, "[data-test='title']")
    INPUT_NOME = (By.ID, 'first-name')
    INPUT_SOBRENOME = (By.ID, 'last-name')
    INPUT_CEP = (By.ID, 'postal-code')
    BOTAO_CONTINUAR = (By.CSS_SELECTOR, "[data-test='continue']")
    BOTAO_FINALIZAR = (By.ID, 'finish')

    def obter_titulo(self, trecho_url):
        self.wait.until(EC.url_contains(trecho_url))
        
        def ler_titulo_visivel(driver):
            elemento = EC.visibility_of_element_located(self.TITULO)(driver)
            return elemento.text if elemento else False

        return self.wait.until(ler_titulo_visivel)

    def preencher_informacoes(self, nome, sobrenome, cep):
        self.wait.until(EC.visibility_of_element_located(self.INPUT_NOME)).send_keys(nome)
        self.driver.find_element(*self.INPUT_SOBRENOME).send_keys(sobrenome)
        self.driver.find_element(*self.INPUT_CEP).send_keys(cep)
        self.driver.find_element(*self.BOTAO_CONTINUAR).click()
    
    def finalizar_compra(self):
        self.wait.until(EC.element_to_be_clickable(self.BOTAO_FINALIZAR)).click()

