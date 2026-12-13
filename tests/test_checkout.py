from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_compra_completa_sucesso(driver, base_url):
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)
    checkout_page = CheckoutPage(driver)

    login_page.abrir(base_url)
    login_page.fazer_login('standard_user', 'secret_sauce')
    assert inventory_page.obter_titulo(driver) == 'Products'
    
    inventory_page.adicionar_produto('sauce-labs-backpack')
    inventory_page.adicionar_produto('sauce-labs-bolt-t-shirt')
    inventory_page.adicionar_produto('sauce-labs-onesie')
    inventory_page.abrir_carrinho()
    assert cart_page.obter_titulo() == 'Your Cart'

    cart_page.ir_para_checkout()
    assert checkout_page.obter_titulo('checkout-step-one.html') == 'Checkout: Your Information'

    checkout_page.preencher_informacoes('standard', 'user', '19144752')
    assert checkout_page.obter_titulo('checkout-step-two.html') == 'Checkout: Overview'
    
    checkout_page.finalizar_compra()
    assert checkout_page.obter_titulo('checkout-complete.html') == 'Checkout: Complete!'
    