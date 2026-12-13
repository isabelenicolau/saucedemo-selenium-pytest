from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_login_sucesso(driver, base_url):
    driver.get(base_url)
    wait = WebDriverWait(driver, 10)
    
    wait.until(EC.visibility_of_element_located((By.ID, 'user-name'))).send_keys('standard_user')
    driver.find_element(By.ID,'password').send_keys('secret_sauce')
    driver.find_element(By.ID, 'login-button').click()
    
    wait.until(EC.url_contains('inventory.html'))
    titulo = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='title']")))    
    assert titulo.text == 'Products'

def test_login_senha_invalida(driver, base_url):
    driver.get(base_url)
    wait = WebDriverWait(driver, 10)

    wait.until(EC.visibility_of_element_located((By.ID, 'user-name'))).send_keys('standard_user')
    driver.find_element(By.ID, 'password').send_keys('senha_errada')
    driver.find_element(By.ID, 'login-button').click()

    titulo = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']")))
    assert 'Username and password do not match' in titulo.text

def test_login_campo_vazio(driver, base_url):
    driver.get(base_url)
    wait = WebDriverWait(driver, 10)

    wait.until(EC.visibility_of_element_located((By.ID, 'user-name'))).send_keys('standard_user')
    driver.find_element(By.ID, 'password').send_keys('')
    driver.find_element(By.ID, 'login-button').click()

    titulo = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']")))
    assert 'Password is required' in titulo.text
