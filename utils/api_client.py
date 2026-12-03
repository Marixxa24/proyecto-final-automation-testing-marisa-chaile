"""Cliente simple para la API pública JSONPlaceholder."""
import logging

import requests

logger = logging.getLogger(__name__)


class ApiClient:
    BASE_URL = "https://jsonplaceholder.typicode.com"
    TIMEOUT = 10  # segundos

    def __init__(self):
        self.sesion = requests.Session()
        self.sesion.headers.update({"Content-Type": "application/json; charset=UTF-8"})

    def _enviar(self, metodo, ruta, **kwargs):
        url = f"{self.BASE_URL}{ruta}"
        logger.info("%s %s", metodo, url)
        respuesta = self.sesion.request(metodo, url, timeout=self.TIMEOUT, **kwargs)
        logger.info("Respuesta %s en %.2fs", respuesta.status_code, respuesta.elapsed.total_seconds())
        return respuesta

    def get(self, ruta, params=None):
        return self._enviar("GET", ruta, params=params)

    def post(self, ruta, datos):
        return self._enviar("POST", ruta, json=datos)

    def put(self, ruta, datos):
        return self._enviar("PUT", ruta, json=datos)

    def delete(self, ruta):
        return self._enviar("DELETE", ruta)
