"""Creación del navegador para las pruebas de UI."""
import logging

from selenium import webdriver

logger = logging.getLogger(__name__)


def crear_driver(headless=False):
    """Crea un Chrome nuevo. Selenium Manager descarga el driver automáticamente."""
    opciones = webdriver.ChromeOptions()
    if headless:
        opciones.add_argument("--headless=new")
    opciones.add_argument("--window-size=1366,768")
    opciones.add_argument("--no-sandbox")
    opciones.add_argument("--disable-dev-shm-usage")
    # Evita el popup de "cambiá tu contraseña" de Chrome que tapa la página
    opciones.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )
    opciones.add_argument("--guest")
    logger.info("Iniciando Chrome (headless=%s)", headless)
    return webdriver.Chrome(options=opciones)
