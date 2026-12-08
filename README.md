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

## Instrucciones para Ejecutar las Pruebas
1. Clona este repositorio en tu computadora local:
   ```bash
   git clone <URL_DE_TU_REPOSITORIO>