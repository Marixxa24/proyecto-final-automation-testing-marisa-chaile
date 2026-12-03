"""Page Object del carrito de compras."""
import logging

from selenium.webdriver.common.by import By

from pages.base_page import BasePage

logger = logging.getLogger(__name__)


class CartPage(BasePage):
    TITULO = (By.CLASS_NAME, "title")
    ITEMS = (By.CLASS_NAME, "cart_item")
    NOMBRES = (By.CLASS_NAME, "inventory_item_name")
    BOTON_CHECKOUT = (By.ID, "checkout")

    def obtener_titulo(self):
        return self.obtener_texto(self.TITULO)

    def nombres_en_carrito(self):
        return [e.text for e in self.driver.find_elements(*self.NOMBRES)]

    def quitar_producto(self, nombre_producto):
        logger.info("Quitando del carrito: %s", nombre_producto)
        boton = (
            By.XPATH,
            f"//div[contains(@class,'inventory_item_name')][text()='{nombre_producto}']"
            "/ancestor::div[@class='cart_item']//button",
        )
        self.hacer_clic(boton)

    def ir_al_checkout(self):
        self.hacer_clic(self.BOTON_CHECKOUT)
        self.esperar_url("checkout-step-one.html")
