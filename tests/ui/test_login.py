"""Pruebas de login: caso exitoso y escenarios negativos leídos desde CSV."""
import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_loader import leer_csv, leer_json

USUARIO_VALIDO = leer_json("datos_prueba.json")["usuario_valido"]
LOGINS_INVALIDOS = leer_csv("usuarios.csv")


@pytest.mark.ui
@pytest.mark.smoke
def test_login_exitoso(driver):
    LoginPage(driver).abrir_login().iniciar_sesion(USUARIO_VALIDO["usuario"], USUARIO_VALIDO["password"])
    inventario = InventoryPage(driver)

    assert "/inventory.html" in inventario.url_actual(), "No se redirigió a la página de productos"
    assert inventario.obtener_titulo() == "Products"


@pytest.mark.ui
@pytest.mark.negativo
@pytest.mark.parametrize("datos", LOGINS_INVALIDOS, ids=[d["caso"] for d in LOGINS_INVALIDOS])
def test_login_invalido_muestra_error(driver, datos):
    login = LoginPage(driver).abrir_login()
    login.iniciar_sesion(datos["usuario"], datos["password"])

    assert login.obtener_error() == datos["error_esperado"]
    assert "/inventory.html" not in login.url_actual(), "No debería haber ingresado"
