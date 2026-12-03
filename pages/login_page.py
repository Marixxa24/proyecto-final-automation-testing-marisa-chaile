"""Page Object de la pantalla de login de SauceDemo."""
import logging

from selenium.webdriver.common.by import By

from pages.base_page import BasePage

logger = logging.getLogger(__name__)


class LoginPage(BasePage):
    CAMPO_USUARIO = (By.ID, "user-name")
    CAMPO_PASSWORD = (By.ID, "password")
    BOTON_LOGIN = (By.ID, "login-button")
    MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def abrir_login(self):
        self.abrir()
        return self

    def iniciar_sesion(self, usuario, password):
        logger.info("Login con usuario '%s'", usuario)
        if usuario:
            self.escribir(self.CAMPO_USUARIO, usuario)
        if password:
            self.escribir(self.CAMPO_PASSWORD, password)
        self.hacer_clic(self.BOTON_LOGIN)

    def obtener_error(self):
        return self.obtener_texto(self.MENSAJE_ERROR)
