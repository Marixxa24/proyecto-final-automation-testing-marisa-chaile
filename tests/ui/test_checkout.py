"""Pruebas del flujo completo de compra (login -> carrito -> checkout)."""
import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.data_loader import leer_json

DATOS = leer_json("datos_prueba.json")
COMPRADORES = DATOS["compradores"]
CHECKOUT_INCOMPLETO = DATOS["checkout_incompleto"]


def _llegar_al_checkout(inventario, producto="Sauce Labs Backpack"):
    """Agrega un producto y avanza hasta el formulario de datos del comprador."""
    inventario.agregar_al_carrito(producto)
    inventario.ir_al_carrito()
    CartPage(inventario.driver).ir_al_checkout()
    return CheckoutPage(inventario.driver)


@pytest.mark.ui
@pytest.mark.smoke
@pytest.mark.parametrize("comprador", COMPRADORES, ids=[c["caso"] for c in COMPRADORES])
def test_compra_completa(sesion_iniciada, comprador):
    checkout = _llegar_al_checkout(sesion_iniciada)
    checkout.completar_datos(comprador["nombre"], comprador["apellido"], comprador["codigo_postal"])
    checkout.esperar_url("checkout-step-two.html")

    assert checkout.obtener_titulo() == "Checkout: Overview"
    assert checkout.obtener_total().startswith("Total: $")

    checkout.finalizar_compra()

    assert checkout.obtener_confirmacion() == "Thank you for your order!"
    assert "/checkout-complete.html" in checkout.url_actual()


@pytest.mark.ui
@pytest.mark.negativo
@pytest.mark.parametrize("datos", CHECKOUT_INCOMPLETO, ids=[d["caso"] for d in CHECKOUT_INCOMPLETO])
def test_checkout_con_datos_incompletos(sesion_iniciada, datos):
    checkout = _llegar_al_checkout(sesion_iniciada)
    checkout.completar_datos(datos["nombre"], datos["apellido"], datos["codigo_postal"])

    assert checkout.obtener_error() == datos["error_esperado"]
    assert "/checkout-step-one.html" in checkout.url_actual(), "No debería avanzar al resumen"
