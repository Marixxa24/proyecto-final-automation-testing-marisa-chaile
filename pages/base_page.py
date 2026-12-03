"""Clase base para todas las páginas (Page Object Model).

Reúne las acciones comunes (buscar, hacer clic, escribir, leer texto)
usando esperas explícitas, para que las páginas hijas no repitan código.
"""
import logging

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

logger = logging.getLogger(__name__)


class BasePage:
    BASE_URL = "https://www.saucedemo.com/"
    TIEMPO_ESPERA = 10  # segundos

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, self.TIEMPO_ESPERA)

    def abrir(self, ruta=""):
        url = self.BASE_URL + ruta
        logger.info("Abriendo %s", url)
        self.driver.get(url)

    def buscar(self, localizador):
        """Espera a que el elemento sea visible y lo devuelve."""
        return self.wait.until(EC.visibility_of_element_located(localizador))

    def buscar_todos(self, localizador):
        """Espera a que haya al menos un elemento y devuelve la lista."""
        return self.wait.until(EC.presence_of_all_elements_located(localizador))

    def hacer_clic(self, localizador):
        logger.info("Clic en %s", localizador)
        self.wait.until(EC.element_to_be_clickable(localizador)).click()

    def escribir(self, localizador, texto):
        logger.info("Escribiendo en %s", localizador)
        campo = self.buscar(localizador)
        campo.clear()
        campo.send_keys(texto)

    def obtener_texto(self, localizador):
        return self.buscar(localizador).text

    def esta_visible(self, localizador):
        try:
            return self.buscar(localizador).is_displayed()
        except Exception:
            return False

    def esperar_url(self, fragmento):
        """Espera a que la URL contenga el fragmento (confirma que cambió la página)."""
        logger.info("Esperando que la URL contenga '%s'", fragmento)
        self.wait.until(EC.url_contains(fragmento))

    def url_actual(self):
        return self.driver.current_url
