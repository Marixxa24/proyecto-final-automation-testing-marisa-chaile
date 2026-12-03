"""Pruebas de API REST sobre JSONPlaceholder (https://jsonplaceholder.typicode.com).

JSONPlaceholder es una API pública de práctica: acepta POST/PUT/DELETE y
responde como si los aplicara, pero no guarda los cambios.
"""
import pytest

from utils.data_loader import leer_json

NUEVO_POST = leer_json("datos_prueba.json")["nuevo_post"]
CAMPOS_POST = {"userId": int, "id": int, "title": str, "body": str}


def _validar_estructura_post(post):
    for campo, tipo in CAMPOS_POST.items():
        assert campo in post, f"Falta el campo '{campo}'"
        assert isinstance(post[campo], tipo), f"'{campo}' debería ser {tipo.__name__}"


@pytest.mark.api
@pytest.mark.smoke
def test_get_post_existente(api):
    respuesta = api.get("/posts/1")

    assert respuesta.status_code == 200
    assert "application/json" in respuesta.headers["Content-Type"]
    post = respuesta.json()
    _validar_estructura_post(post)
    assert post["id"] == 1


@pytest.mark.api
def test_get_lista_de_posts(api):
    respuesta = api.get("/posts")

    assert respuesta.status_code == 200
    posts = respuesta.json()
    assert isinstance(posts, list)
    assert len(posts) == 100
    _validar_estructura_post(posts[0])


@pytest.mark.api
@pytest.mark.negativo
def test_get_post_inexistente_devuelve_404(api):
    respuesta = api.get("/posts/99999")

    assert respuesta.status_code == 404
    assert respuesta.json() == {}


@pytest.mark.api
@pytest.mark.smoke
def test_post_crea_un_recurso(api):
    respuesta = api.post("/posts", NUEVO_POST)

    assert respuesta.status_code == 201
    creado = respuesta.json()
    assert creado["title"] == NUEVO_POST["title"]
    assert creado["body"] == NUEVO_POST["body"]
    assert creado["userId"] == NUEVO_POST["userId"]
    assert isinstance(creado["id"], int)


@pytest.mark.api
def test_put_actualiza_un_post(api):
    cambios = {"id": 1, "title": "Título actualizado", "body": "Texto nuevo", "userId": 1}
    respuesta = api.put("/posts/1", cambios)

    assert respuesta.status_code == 200
    assert respuesta.json()["title"] == "Título actualizado"


@pytest.mark.api
def test_delete_elimina_un_post(api):
    respuesta = api.delete("/posts/1")

    assert respuesta.status_code == 200
    assert respuesta.json() == {}


@pytest.mark.api
def test_encadenado_usuario_y_sus_posts(api):
    """Flujo encadenado: obtengo un usuario y con su id pido sus posts."""
    usuario = api.get("/users/1").json()
    assert usuario["id"] == 1
    assert "@" in usuario["email"]

    respuesta = api.get("/posts", params={"userId": usuario["id"]})
    posts = respuesta.json()

    assert respuesta.status_code == 200
    assert len(posts) > 0
    assert all(post["userId"] == usuario["id"] for post in posts)
