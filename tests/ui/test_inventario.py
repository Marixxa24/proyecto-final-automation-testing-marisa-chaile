"""Pruebas de la página de productos: contenido, interfaz y ordenamiento."""
import pytest


@pytest.mark.ui
@pytest.mark.smoke
def test_inventario_muestra_productos(sesion_iniciada):
    inventario = sesion_iniciada

    assert inventario.driver.title == "Swag Labs"
    assert inventario.cantidad_productos() == 6, "Se esperaban 6 productos en el catálogo"
    assert inventario.esta_visible(inventario.MENU), "El menú no está visible"
    assert inventario.esta_visible(inventario.FILTRO), "El filtro no está visible"


@pytest.mark.ui
@pytest.mark.parametrize(
    "opcion, descendente",
    [("lohi", False), ("hilo", True)],
    ids=["precio_menor_a_mayor", "precio_mayor_a_menor"],
)
def test_ordenar_por_precio(sesion_iniciada, opcion, descendente):
    inventario = sesion_iniciada
    inventario.ordenar_por(opcion)
    precios = inventario.precios_productos()

    assert precios == sorted(precios, reverse=descendente), f"Precios mal ordenados: {precios}"


@pytest.mark.ui
def test_ordenar_por_nombre_z_a(sesion_iniciada):
    inventario = sesion_iniciada
    inventario.ordenar_por("za")
    nombres = inventario.nombres_productos()

    assert nombres == sorted(nombres, reverse=True), f"Nombres mal ordenados: {nombres}"
