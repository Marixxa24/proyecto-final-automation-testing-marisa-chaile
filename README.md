# Proyecto Final – Framework de Automatización de Pruebas

Framework de testing automatizado en **Python** que combina pruebas de **interfaz (UI)** sobre la tienda demo [SauceDemo](https://www.saucedemo.com/) y pruebas de **API REST** sobre [JSONPlaceholder](https://jsonplaceholder.typicode.com/). Usa el patrón **Page Object Model**, lee los datos de prueba desde archivos externos, guarda capturas de pantalla cuando una prueba falla y genera un reporte HTML con los resultados.

Trabajo Final Integrador del curso **Automatización QA – Talento Tech** · Marisa Chaile.

## Tecnologías utilizadas

| Herramienta | Uso |
|---|---|
| Python 3.10+ | Lenguaje principal |
| Pytest | Framework de testing (fixtures, parametrización, markers) |
| Selenium WebDriver | Automatización del navegador (Chrome) |
| Requests | Pruebas de API REST |
| pytest-html | Reporte HTML con estado, duración y capturas |
| logging | Registro de los pasos de cada ejecución |
| Git + GitHub | Control de versiones (ramas por funcionalidad) |
| GitHub Actions | Ejecución automática de las pruebas en cada push |

## Estructura del proyecto

```
proyecto-final-automation-testing-marisa-chaile/
├── pages/                   # Page Object Model: una clase por pantalla
│   ├── base_page.py         # Acciones comunes con esperas explícitas
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── ui/                  # Pruebas de interfaz (Selenium)
│   │   ├── test_login.py
│   │   ├── test_inventario.py
│   │   ├── test_carrito.py
│   │   └── test_checkout.py
│   └── api/                 # Pruebas de API (Requests)
│       └── test_posts_api.py
├── utils/
│   ├── driver_factory.py    # Crea el navegador (normal o headless)
│   ├── api_client.py        # Cliente HTTP para JSONPlaceholder
│   ├── validaciones.py      # Validaciones reutilizables: código HTTP, estructura y claves
│   └── data_loader.py       # Lee datos desde CSV y JSON
├── data/
│   ├── usuarios.csv         # Logins inválidos y su mensaje de error
│   └── datos_prueba.json    # Usuario válido, carritos, compradores, post nuevo
├── conftest.py              # Fixtures (driver, login, api) y captura en fallos
├── pytest.ini               # Markers, reporte HTML y configuración de logging
├── requirements.txt
└── .github/workflows/pruebas.yml   # CI con GitHub Actions
```

Al ejecutar se generan (y no se suben al repo):

- `reports/reporte.html`: reporte de resultados.
- `reports/screenshots/`: capturas de las pruebas de UI que fallaron.
- `logs/ejecucion.log`: log detallado de la ejecución.

## Qué se prueba

**UI – SauceDemo (19 casos, contando la parametrización)**

| Archivo | Casos |
|---|---|
| `test_login.py` | Login exitoso · 5 logins inválidos desde `usuarios.csv` (usuario bloqueado, contraseña incorrecta, usuario inexistente, sin usuario, sin contraseña) |
| `test_inventario.py` | Se muestran los 6 productos, el menú y el filtro · Ordenar por precio (ascendente y descendente) · Ordenar por nombre Z-A |
| `test_carrito.py` | Agregar 1, 2 y 3 productos (desde JSON) y verificar el contador y el carrito · Quitar un producto |
| `test_checkout.py` | Compra completa de punta a punta con 2 compradores · 3 checkouts con datos incompletos (negativos) |

**API – JSONPlaceholder (8 casos)**

| Método | Caso |
|---|---|
| GET | Obtener un post y validar estructura (`dict`) y contenido · Listar los 100 posts · Post inexistente → 404 · Endpoint inexistente → 404 |
| POST | Crear un post → 201 con los datos enviados |
| PUT | Actualizar un post → 200 |
| DELETE | Eliminar un post → 200 |
| Encadenado | Obtener un usuario y, con su `id`, pedir sus posts |

Cada prueba de API valida el **código HTTP**, la **estructura** de la respuesta (`isinstance` con `dict` o `list`) y su **contenido**, usando las funciones de `utils/validaciones.py`.

Cada prueba de UI abre su propio navegador, así que **las pruebas son independientes**: si una falla, no afecta a las demás.

## Instalación

Necesitás **Python 3.10 o superior** y **Google Chrome**. El driver de Chrome lo descarga Selenium automáticamente.

```bash
git clone https://github.com/Marixxa24/proyecto-final-automation-testing-marisa-chaile.git
cd proyecto-final-automation-testing-marisa-chaile

python -m venv venv
# Windows
venv\Scripts\activate
# Linux / macOS
source venv/bin/activate

pip install -r requirements.txt
```

## Cómo ejecutar las pruebas

```bash
pytest                    # todas las pruebas (UI + API)
pytest -m ui              # solo interfaz
pytest -m api             # solo API
pytest -m smoke           # solo las pruebas críticas
pytest -m negativo        # solo los escenarios de error
pytest --headless         # sin abrir la ventana de Chrome
pytest tests/ui/test_login.py   # un archivo puntual
```

El reporte se genera siempre en `reports/reporte.html` (está configurado en `pytest.ini`).

## Cómo interpretar los reportes

**Reporte HTML (`reports/reporte.html`)**: abrilo con doble clic en el navegador.
- Arriba hay un resumen con la cantidad de pruebas **Passed** (verde), **Failed** (rojo), **Skipped** y **Errors**. Se puede filtrar por estado haciendo clic en cada uno.
- La tabla muestra cada prueba con su resultado y su **duración**. El nombre entre corchetes indica el conjunto de datos usado, por ejemplo `test_login_invalido_muestra_error[usuario_bloqueado]`.
- Al desplegar una prueba fallida se ve el error, la línea del `assert` que no se cumplió, el log de esa prueba y la **captura de pantalla** del momento del fallo.

**Capturas (`reports/screenshots/`)**: se nombran `nombreDelTest_AAAA-MM-DD_HH-MM-SS.png`.

**Log (`logs/ejecucion.log`)**: registra paso a paso qué hizo cada prueba (páginas abiertas, clics, datos ingresados, peticiones HTTP con su código de respuesta y tiempo). Es lo primero que conviene mirar para depurar un fallo.

## Integración continua (GitHub Actions)

En cada `push` o pull request, el workflow `.github/workflows/pruebas.yml` instala las dependencias y ejecuta toda la suite con Chrome en modo headless. El reporte, las capturas y el log quedan guardados como **artefacto** (`reporte-pruebas`) en la pestaña **Actions** del repositorio.

## Flujo de trabajo con Git

Cada funcionalidad se desarrolló en su propia rama y se fusionó en `main`:

- `feature/page-object-model`: estructura del proyecto, Page Objects y utilidades
- `feature/pruebas-ui`: pruebas de interfaz y datos de prueba
- `feature/pruebas-api`: pruebas de API REST
- `feature/reportes-ci`: capturas, logging, reportes y GitHub Actions
- `feature/validaciones-api`: validaciones reutilizables y logs detallados en las pruebas de API
