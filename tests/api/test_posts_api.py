"""Pruebas de API REST sobre JSONPlaceholder (https://jsonplaceholder.typicode.com).

JSONPlaceholder es una API pública de práctica: acepta POST/PUT/DELETE y
responde como si los aplicara, pero no guarda los cambios en el servidor.
"""
import logging

import pytest

from utils.data_loader import leer_json
from utils.validaciones import validar_claves, validar_estructura, validar_status

logger = logging.getLogger(__name__)

NUEVO_POST = leer_json("datos_prueba.json")["nuevo_post"]
CLAVES_POST = {"userId": int, "id": int, "title": str, "body": str}


@pytest.mark.api
@pytest.mark.smoke
def test_get_post_existente(api):
    respuesta = api.get("/posts/1")

    validar_status(respuesta, 200)
    assert "application/json" in respuesta.headers["Content-Type"]
    post = respuesta.json()
    validar_estructura(post, dict)
    validar_claves(post, CLAVES_POST)

    logger.info("Validando contenido del post")
    assert post["id"] == 1
    assert post["userId"] == 1


@pytest.mark.api
def test_get_lista_de_posts(api):
    respuesta = api.get("/posts")

    validar_status(respuesta, 200)
    posts = respuesta.json()
    validar_estructura(posts, list)
    validar_claves(posts[0], CLAVES_POST)

    logger.info("Validando contenido: cantidad de posts")
    assert len(posts) == 100


@pytest.mark.api
@pytest.mark.negativo
def test_get_post_inexistente_devuelve_404(api):
    respuesta = api.get("/posts/99999")

    validar_status(respuesta, 404)
    logger.info("Validando que el cuerpo venga vacío")
    assert respuesta.json() == {}


@pytest.mark.api
@pytest.mark.negativo
def test_endpoint_inexistente_devuelve_404(api):
    respuesta = api.get("/endpoint-inexistente")

    validar_status(respuesta, 404)


@pytest.mark.api
@pytest.mark.smoke
def test_post_crea_un_recurso(api):
    respuesta = api.post("/posts", NUEVO_POST)

    validar_status(respuesta, 201)
    creado = respuesta.json()
    validar_estructura(creado, dict)
    validar_claves(creado, CLAVES_POST)

    logger.info("Validando que lo creado coincida con lo enviado")
    assert creado["title"] == NUEVO_POST["title"]
    assert creado["body"] == NUEVO_POST["body"]
    assert creado["userId"] == NUEVO_POST["userId"]


@pytest.mark.api
def test_put_actualiza_un_post(api):
    cambios = {"id": 1, "title": "Título actualizado", "body": "Texto nuevo", "userId": 1}
    respuesta = api.put("/posts/1", cambios)

    validar_status(respuesta, 200)
    actualizado = respuesta.json()
    validar_estructura(actualizado, dict)

    logger.info("Validando contenido actualizado")
    assert actualizado["title"] == "Título actualizado"


@pytest.mark.api
def test_delete_elimina_un_post(api):
    respuesta = api.delete("/posts/1")

    validar_status(respuesta, 200)
    cuerpo = respuesta.json()
    validar_estructura(cuerpo, dict)
    logger.info("Validando que el cuerpo del DELETE venga vacío")
    assert cuerpo == {}


@pytest.mark.api
def test_encadenado_usuario_y_sus_posts(api):
    """Flujo encadenado: obtengo un usuario y con su id pido sus posts."""
    logger.info("Paso 1: obtener el usuario 1")
    respuesta_usuario = api.get("/users/1")
    validar_status(respuesta_usuario, 200)
    usuario = respuesta_usuario.json()
    validar_estructura(usuario, dict)
    assert usuario["id"] == 1
    assert "@" in usuario["email"]

    logger.info("Paso 2: pedir los posts del usuario %s", usuario["id"])
    respuesta_posts = api.get("/posts", params={"userId": usuario["id"]})
    validar_status(respuesta_posts, 200)
    posts = respuesta_posts.json()
    validar_estructura(posts, list)

    logger.info("Validando que todos los posts pertenezcan al usuario")
    assert len(posts) > 0
    assert all(post["userId"] == usuario["id"] for post in posts)
