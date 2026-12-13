from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_compra_completa_sucesso(driver, base_url):
    driver.get(base_url)
    wait = WebDriverWait(driver, 10)

    wait.until(EC.visibility_of_element_located((By.ID, 'user-name'))).send_keys('standard_user')
    driver.find_element(By.ID,'password').send_keys('secret_sauce')
    driver.find_element(By.ID, 'login-button').click()
    
    wait.until(EC.url_contains('inventory.html'))
    titulo = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='title']")))    
    assert titulo.text == 'Products'

    driver.find_element(By.ID, 'add-to-cart-sauce-labs-backpack').click()
    driver.find_element(By.ID, 'add-to-cart-sauce-labs-bolt-t-shirt').click()
    driver.find_element(By.ID, 'add-to-cart-sauce-labs-onesie').click()
    driver.find_element(By.ID, 'add-to-cart-sauce-labs-bike-light').click()
    driver.find_element(By.ID, 'add-to-cart-sauce-labs-fleece-jacket').click()
    driver.find_element(By.ID, 'add-to-cart-test.allthethings()-t-shirt-(red)').click()
    driver.find_element(By.CSS_SELECTOR, "[data-test='shopping-cart-link']").click()

    wait.until(EC.url_contains('cart.html'))
    titulo = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='title']")))
    assert titulo.text == 'Your Cart'

    driver.find_element(By.ID, 'checkout').click()

    wait.until(EC.url_contains('checkout-step-one.html'))
    titulo = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='title']")))
    assert titulo.text == 'Checkout: Your Information'

    driver.find_element(By.ID, 'first-name').send_keys('standard')
    driver.find_element(By.ID, 'last-name').send_keys('user')
    driver.find_element(By.ID, 'postal-code').send_keys('19144752')
    driver.find_element(By.CSS_SELECTOR, "[data-test='continue']").click()

    wait.until(EC.url_contains('checkout-step-two.html'))
    titulo = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='title']")))
    assert titulo.text == 'Checkout: Overview'

    driver.find_element(By.CSS_SELECTOR, "[class='btn btn_action btn_medium cart_button']").click()
    titulo = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='title']")))
    assert titulo.text == 'Checkout: Complete!'

    