"""Pruebas del carrito con distintos conjuntos de productos (datos desde JSON)."""
import pytest

from pages.cart_page import CartPage
from utils.data_loader import leer_json

CARRITOS = leer_json("datos_prueba.json")["carritos"]


@pytest.mark.ui
@pytest.mark.smoke
@pytest.mark.parametrize("carrito", CARRITOS, ids=[c["caso"] for c in CARRITOS])
def test_agregar_productos_al_carrito(sesion_iniciada, carrito):
    inventario = sesion_iniciada
    for producto in carrito["productos"]:
        inventario.agregar_al_carrito(producto)

    assert inventario.cantidad_en_carrito() == len(carrito["productos"])

    inventario.ir_al_carrito()
    pagina_carrito = CartPage(inventario.driver)

    assert pagina_carrito.obtener_titulo() == "Your Cart"
    assert sorted(pagina_carrito.nombres_en_carrito()) == sorted(carrito["productos"])


@pytest.mark.ui
def test_quitar_producto_del_carrito(sesion_iniciada):
    inventario = sesion_iniciada
    inventario.agregar_al_carrito("Sauce Labs Backpack")
    inventario.agregar_al_carrito("Sauce Labs Bike Light")
    inventario.ir_al_carrito()

    pagina_carrito = CartPage(inventario.driver)
    pagina_carrito.quitar_producto("Sauce Labs Backpack")

    assert pagina_carrito.nombres_en_carrito() == ["Sauce Labs Bike Light"]
