from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    INPUT_USUARIO = (By.ID, 'user-name')
    INPUT_SENHA = (By.ID, 'password')
    BOTAO_LOGIN = (By.ID, 'login-button')
    MENSAGEM_ERRO = (By.CSS_SELECTOR, "[data-test='error']")

    def abrir(self, url):
        self.driver.get(url)

    def fazer_login(self, usuario, senha):   
        self.wait.until(EC.visibility_of_element_located(self.INPUT_USUARIO)).send_keys(usuario)
        self.driver.find_element(*self.INPUT_SENHA).send_keys(senha)
        self.driver.find_element(*self.BOTAO_LOGIN).click()
        
    def obter_mensagem_erro(self):
        elemento = self.wait.until(EC.visibility_of_element_located(self.MENSAGEM_ERRO))
        return elemento.text
    

        