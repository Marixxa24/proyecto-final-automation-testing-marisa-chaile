"""Page Object de la página de productos (inventario)."""
import logging

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage

logger = logging.getLogger(__name__)


class InventoryPage(BasePage):
    TITULO = (By.CLASS_NAME, "title")
    PRODUCTOS = (By.CLASS_NAME, "inventory_item")
    NOMBRES = (By.CLASS_NAME, "inventory_item_name")
    PRECIOS = (By.CLASS_NAME, "inventory_item_price")
    FILTRO = (By.CLASS_NAME, "product_sort_container")
    MENU = (By.ID, "react-burger-menu-btn")
    BADGE_CARRITO = (By.CLASS_NAME, "shopping_cart_badge")
    LINK_CARRITO = (By.CLASS_NAME, "shopping_cart_link")

    def obtener_titulo(self):
        return self.obtener_texto(self.TITULO)

    def cantidad_productos(self):
        return len(self.buscar_todos(self.PRODUCTOS))

    def nombres_productos(self):
        return [e.text for e in self.buscar_todos(self.NOMBRES)]

    def precios_productos(self):
        # "$29.99" -> 29.99
        return [float(e.text.replace("$", "")) for e in self.buscar_todos(self.PRECIOS)]

    def ordenar_por(self, opcion):
        """opcion: 'az', 'za', 'lohi' (menor a mayor) o 'hilo' (mayor a menor)."""
        logger.info("Ordenando productos por '%s'", opcion)
        Select(self.buscar(self.FILTRO)).select_by_value(opcion)

    def agregar_al_carrito(self, nombre_producto):
        """Hace clic en 'Add to cart' del producto con ese nombre."""
        logger.info("Agregando al carrito: %s", nombre_producto)
        boton = (
            By.XPATH,
            f"//div[contains(@class,'inventory_item_name')][text()='{nombre_producto}']"
            "/ancestor::div[@class='inventory_item']//button",
        )
        self.hacer_clic(boton)

    def cantidad_en_carrito(self):
        """Número que muestra el ícono del carrito (0 si no hay badge)."""
        badges = self.driver.find_elements(*self.BADGE_CARRITO)
        return int(badges[0].text) if badges else 0

    def ir_al_carrito(self):
        self.hacer_clic(self.LINK_CARRITO)
        self.esperar_url("cart.html")
