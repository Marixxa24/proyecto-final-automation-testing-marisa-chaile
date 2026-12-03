"""Configuración compartida de Pytest: navegador, login y capturas en fallos."""
import logging
from datetime import datetime
from pathlib import Path

import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.api_client import ApiClient
from utils.data_loader import leer_json
from utils.driver_factory import crear_driver

logger = logging.getLogger(__name__)
CARPETA_CAPTURAS = Path(__file__).resolve().parent / "reports" / "screenshots"


def pytest_addoption(parser):
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Ejecuta Chrome sin abrir la ventana (útil para CI).",
    )


@pytest.fixture
def driver(request):
    """Un navegador nuevo por test: así las pruebas son independientes entre sí."""
    navegador = crear_driver(headless=request.config.getoption("--headless"))
    yield navegador
    logger.info("Cerrando navegador")
    navegador.quit()


@pytest.fixture
def sesion_iniciada(driver):
    """Deja al usuario logueado en la página de productos."""
    datos = leer_json("datos_prueba.json")["usuario_valido"]
    LoginPage(driver).abrir_login().iniciar_sesion(datos["usuario"], datos["password"])
    return InventoryPage(driver)


@pytest.fixture(scope="session")
def api():
    return ApiClient()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Si un test de UI falla, guarda una captura y la agrega al reporte HTML."""
    resultado = yield
    reporte = resultado.get_result()
    if reporte.when != "call" or not reporte.failed:
        return

    navegador = item.funcargs.get("driver")
    if navegador is None:  # tests de API: no hay pantalla para capturar
        return

    CARPETA_CAPTURAS.mkdir(parents=True, exist_ok=True)
    fecha_hora = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    nombre_test = "".join(c if c.isalnum() or c in "-_" else "_" for c in item.name)
    ruta = CARPETA_CAPTURAS / f"{nombre_test}_{fecha_hora}.png"
    navegador.save_screenshot(str(ruta))
    logger.error("Test fallido. Captura guardada en %s", ruta)

    pytest_html = item.config.pluginmanager.getplugin("html")
    if pytest_html:
        extras = getattr(reporte, "extras", [])
        extras.append(pytest_html.extras.image(navegador.get_screenshot_as_base64(), "Captura del fallo"))
        reporte.extras = extras
