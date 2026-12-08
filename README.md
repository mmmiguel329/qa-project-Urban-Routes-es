# Proyecto Urban Routes - Automatización de Pruebas (Sprint 9)

## Descripción del Proyecto
Suite de pruebas automatizadas End-to-End (E2E) para la aplicación web **Urban Routes**. El proyecto valida el flujo completo para solicitar un taxi: configuración de ruta (origen y destino), selección de tarifa Comfort, validación de número telefónico mediante código SMS, vinculación de tarjeta de crédito, solicitud de requisitos adicionales (mensaje para el conductor, manta y pañuelos, y 2 helados) y confirmación de asignación de conductor.

## Tecnologías y Técnicas Utilizadas
* **Lenguaje:** Python 3
* **Automatización Web:** Selenium WebDriver
* **Framework de Pruebas:** Pytest
* **Patrón de Diseño:** Page Object Model (POM) para separar la lógica de localización e interacción de elementos de las aserciones de prueba.
* **Interceptación de Logs de Red (CDP):** Extracción automática del código de confirmación SMS desde los registros de rendimiento de Chrome.
* **Esperas Explícitas (`WebDriverWait`):** Sincronización dinámica de elementos interactivos y modales en el DOM.

## Pruebas incluidas
1. Configurar la ruta (dirección de origen y destino)
2. Seleccionar la tarifa Comfort
3. Rellenar el número de teléfono con el código de confirmación
4. Agregar una tarjeta de crédito
5. Escribir un mensaje para el conductor
6. Pedir manta y pañuelos
7. Pedir 2 helados
8. Verificar que aparece el modal de búsqueda de taxi
9. Esperar la información del conductor en el modal

## Instrucciones para Ejecutar las Pruebas
1. Instala Google Chrome si aún no lo tienes.
2. Clona este repositorio en tu computadora local:
   ```bash
   git clone https://github.com/mmmiguel329/qa-project-Urban-Routes-es.git
   cd qa-project-Urban-Routes-es
   ```
3. Crea y activa un entorno virtual:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate        # Windows
   source .venv/bin/activate     # macOS / Linux
   ```
4. Instala las dependencias:
   ```bash
   pip install selenium pytest
   ```
5. Genera un servidor en la plataforma de TripleTen y pega su URL completa, incluyendo `?lng=es`, en la variable `urban_routes_url` del archivo `data.py`.
6. Ejecuta las pruebas:
   ```bash
   pytest main.py -v
   ```

**Nota:** las pruebas se ejecutan en orden y comparten el mismo navegador, así que ejecuta el archivo completo y no pruebas sueltas.