"""Validaciones reutilizables para las pruebas de API."""
import logging

logger = logging.getLogger(__name__)


def validar_status(respuesta, status_esperado):
    """Verifica el código HTTP y, si no coincide, explica qué llegó."""
    logger.info("Validando código HTTP: se espera %s", status_esperado)
    assert respuesta.status_code == status_esperado, (
        f"Se esperaba el código HTTP {status_esperado}, pero se recibió {respuesta.status_code}"
    )


def validar_estructura(datos, tipo_esperado):
    """Verifica que la respuesta JSON sea del tipo esperado (dict, list...)."""
    logger.info("Validando estructura: se espera %s", tipo_esperado.__name__)
    assert isinstance(datos, tipo_esperado), (
        f"Se esperaba una estructura {tipo_esperado.__name__}, pero se recibió {type(datos).__name__}"
    )


def validar_claves(datos, claves_y_tipos):
    """Verifica que existan las claves y que cada valor tenga el tipo correcto."""
    logger.info("Validando claves: %s", ", ".join(claves_y_tipos))
    for clave, tipo in claves_y_tipos.items():
        assert clave in datos, f"Falta la clave '{clave}'"
        assert isinstance(datos[clave], tipo), f"'{clave}' debería ser {tipo.__name__}"
