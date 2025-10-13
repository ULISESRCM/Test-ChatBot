# 🧪 Automatización de Pruebas del Chatbot BOTI

## 📋 Descripción General

Este script automatiza las pruebas funcionales del **chatbot Boti (Buenos Aires Ciudad)** en **WhatsApp Web**, utilizando **Selenium** y **Pandas**.  
Permite ejecutar pruebas masivas a partir de un archivo CSV que contiene los disparadores y respuestas esperadas, validando automáticamente el comportamiento del bot y generando un informe detallado en formato `.csv`.

---

## 🧰 Tecnologías Utilizadas

- **Python 3.10+**
- **Selenium WebDriver (ChromeDriver)**
- **Pandas**

---

## 📂 Estructura del Proyecto

```
├── boti_test.py                  # Script principal de automatización
├── lista_dispas_cux.csv          # Dataset de disparadores y respuestas esperadas
├── resultados_test_dispas.csv    # Resultados generados automáticamente
└── README.md                     # Documentación técnica
```

---

## 🧠 Flujo General del Script

1. **Inicialización del entorno:**
   - Configura Chrome con un perfil de usuario existente (`user-data-dir`) para evitar reescanear el código QR de WhatsApp.
   - Abre **WhatsApp Web** y **SharePoint** en pestañas separadas.

2. **Carga de datos:**
   - Lee el archivo `lista_dispas_cux.csv`, que contiene los siguientes campos:
     - `rulname`: Identificador interno del flujo.
     - `titulo_corto`: Texto resumen del flujo.
     - `disparador`: Palabras clave o frases que activan el flujo (separadas por `;`).
     - `respuesta_esperada`: Respuesta que el bot debería devolver.

3. **Ejecución de pruebas:**
   - Selecciona el contacto **“Buenos Aires Ciudad”**. (o remplazar por: +54 9 11 5050-0147)
   - Para cada flujo (`rulname`), itera por sus disparadores.
   - Antes de cada prueba:
     - Limpia el chat de WhatsApp (`limpiar_chat()`).
     - Ejecuta comandos de reinicio (`@reset_user`, `@clean`). **Esto evita que respuestas anteriores influyan en la nueva respuesta**
   - Envía el disparador, captura la respuesta del bot y la compara con la esperada.

4. **Validación de resultados:**
   - **APROBADO:** Coincidencia exacta o contiene el título corto.
   - **DESAPROBADO:** La respuesta coincide con la esperada de otro CUX que existe en los datos cargados.
   - **FALLIDO:** No coincide con ninguna respuesta esperada de los CUX cargados o error técnico.
   - En casos fallidos, busca en **SharePoint** para obtener el `rulname` relacionado a la respuesta obtenida.

5. **Exportación de resultados:**
   - Genera `resultados_test_dispas.csv` con las columnas:
     - `rulname`
     - `estado`
     - `observaciones`
     - `disparador`

6. **Resumen final en consola:**
   - Cantidad total de pruebas.
   - Porcentajes de aprobadas, desaprobadas, fallidas y con error.
   - Listado detallado por categoría.

---

## ⚙️ Configuración Previa

1. Instalar dependencias:
   ```bash
   pip install selenium pandas emoji pyperclip
   ```

2. Descargar e instalar **ChromeDriver** compatible con tu versión de Google Chrome.

3. Actualizar en el script la ruta del perfil de Chrome:
   ```python
   options.add_argument("user-data-dir=C:\\Users\\<usuario>\\AppData\\Local\\Google\\Chrome\\User Data\\Profile 8")
   ```

4. Asegurarse de tener iniciada sesión en WhatsApp Web con ese perfil.

5. Colocar los CSV (`lista_dispas_cux.csv`) en el mismo directorio del script.

6. Puede que los xpath usados difieran de la version de Google Chrome.

---

## 🧾 Archivos de Entrada y Salida

### Entrada → `lista_dispas_cux.csv`
Ejemplo de formato:
| rulname | titulo_corto | disparador | respuesta_esperada |
|----------|--------------|-------------|--------------------|
| flujo_01 | inicio       | hola;hi     | hola, ¿cómo estás? |

### Salida → `resultados_test_dispas.csv`
Ejemplo:
| rulname | estado | observaciones | disparador |
|----------|---------|----------------|-------------|
| flujo_01 | APROBADO | Match directo | hola |

---

## 🧩 Funciones Principales

| Función | Descripción |
|----------|-------------|
| `limpiar_chat()` | Vacía el historial del chat de prueba. |
| `enviar_mensaje_y_obtener_respuesta(mensaje)` | Envía un disparador y captura la respuesta del bot. |
| `comandos()` | Ejecuta comandos internos de mantenimiento del bot (`@reset_user`, `@clean`). |
| `normalizar_texto(texto)` | Limpia texto eliminando mayúsculas, espacios, y tildes. |
| `limpiar_respuesta_bot(respuesta)` | Quita caracteres especiales, prefijos de opciones y horas. |
| `parsear_disparadores(string)` | Convierte una lista separada por `;` en un array de disparadores. |
| `limpiar_espacios_y_unicode(texto)` | Normaliza caracteres Unicode y espacios extra. |

---

## 🚀 Ejecución

Desde una terminal en el mismo directorio:
```bash
python boti_test.py
```

Durante la ejecución:
- Se abrirá **Chrome** con WhatsApp Web y SharePoint.
- No cierres las ventanas hasta que finalice el proceso, pero si se peuden minimizar durante el mismo.
- El progreso y los resultados parciales se mostrarán en consola para monitorear entiempo real.

---

## 🧩 Resultados y Diagnóstico

- Los resultados se exportan automáticamente a `resultados_test_dispas.csv`.
- Se imprime un resumen final con métricas y los casos según su estado.
- Si el estado es **FALLIDO**, se intenta identificar el flujo correcto desde SharePoint.

---

## 🛠️ Posibles Errores y Soluciones

| Error | Causa probable | Solución |
|-------|----------------|-----------|
| `selenium.common.exceptions.NoSuchElementException` | Cambios en el DOM de WhatsApp Web | Actualizar los XPaths en el script |
| `TimeoutException` | Lenta carga de WhatsApp o SharePoint | Aumentar los tiempos de espera en `WebDriverWait` |
| `FileNotFoundError` | Archivos CSV no encontrados | Verificar que estén en el mismo directorio |
| `pyperclip not found` | Dependencia faltante | Ejecutar `pip install pyperclip` |

---

## 👨‍💻 Autor y Uso

**Autor:** Ulises RCM  
**Rol:** Analista QA
**Propósito:** Automatización de testing funcional del chatbot BOTI – Gobierno de la Ciudad de Buenos Aires.  
**Versión:** 1.0.0  
**Fecha:** Octubre 2025  
