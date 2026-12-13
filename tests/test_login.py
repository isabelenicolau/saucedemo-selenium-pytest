from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_login_sucesso(driver, base_url):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    login_page.abrir(base_url)
    login_page.fazer_login('standard_user', 'secret_sauce')

    assert inventory_page.obter_titulo(driver) == 'Products'
       
def test_login_senha_invalida(driver, base_url):
    login_page = LoginPage(driver)
    login_page.abrir(base_url)
    login_page.fazer_login('standard_user', 'senha_errada')
    
    erro = login_page.obter_mensagem_erro()
    assert 'Username and password do not match' in erro

def test_login_campo_vazio(driver, base_url):
    login_page = LoginPage(driver)
    login_page.abrir(base_url)
    login_page.fazer_login('standard_user', '')
    
    erro = login_page.obter_mensagem_erro()
    assert 'Password is required' in erro
