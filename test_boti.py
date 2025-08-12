# Importa las librerías necesarias
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time

# Configuración del driver de Chrome para Selenium
# El objeto Options te permite configurar el navegador
options = webdriver.ChromeOptions()
# Añade el path del perfil de Chrome para que no necesites escanear el QR cada vez
# Asegúrate de que este path sea correcto en tu sistema
options.add_argument("user-data-dir=C:\\Users\\ulise\\AppData\\Local\\Google\\Chrome\\User Data\\Default")
# Inicializa el driver de Chrome con las opciones configuradas
driver = webdriver.Chrome(options=options)

# Abre la página de WhatsApp Web y espera a que cargue
driver.get('https://web.whatsapp.com/')
# Espera implícitamente hasta 10 segundos por si algún elemento tarda en cargar
driver.implicitly_wait(10)

# Lee el archivo CSV con los datos de prueba
# Solo se necesita la columna 'disparadores'
contact_df = pd.read_csv('CUX-QA-ViolenciaLaboral.csv')

# Define el nombre del contacto (el chatbot) para las pruebas
contact_name = "Buenos Aires Ciudad"

# Agrega una nueva columna al DataFrame para guardar el resultado de cada prueba
contact_df['Estado'] = ''

# --- PASOS INICIALES PARA ENCONTRAR Y SELECCIONAR EL CHAT ---
# Localiza la barra de búsqueda en el panel lateral de WhatsApp
search_bar = driver.find_element(By.XPATH, '//*[@id="side"]/div[1]/div/div[2]/div/div/div[1]')
# Limpia la barra de búsqueda antes de escribir
search_bar.clear()
# Escribe el nombre del contacto en la barra de búsqueda
search_bar.send_keys(contact_name)

# Localiza y selecciona el chat del contacto buscado
contact_element = driver.find_element(By.XPATH, f'//*[@title="{contact_name}"]')
contact_element.click()
# Pequeña pausa para que el chat se abra completamente
time.sleep(2)

# --- CONFIGURACIÓN DE RESPUESTAS ESPERADAS ESTÁTICAS ---
# Los valores para la validación son ahora estáticos y no se leen del CSV
# Se normalizan de inmediato para asegurar una comparación consistente
static_expected_response = 'Si no te pagaron el sueldo, te echaron sin causa o viviste una situación de violencia laboral, te podemos ayudar.'.strip().lower()
static_short_title = 'Violencia laboral'.strip().lower()

# --- INICIO DEL CICLO PRINCIPAL DE PRUEBAS ---
# Itera sobre cada fila (cada prueba) en el DataFrame
for index, contact in contact_df.iterrows():
    # --- SECCIÓN PARA LIMPIAR EL CHAT EN CADA ITERACIÓN ---
    # Esto asegura que cada prueba se realice en un entorno limpio
    print(f"Limpiando el chat antes de enviar: '{contact['disparadores']}'...")
    
    # 1. Localiza y hace clic en el botón de los 3 puntos (menú del chat)
    three_dots_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//*[@id="main"]/header/div[3]/div/div[2]/div/button/span'))
    )
    three_dots_button.click()
    time.sleep(1)

    # 2. Localiza y hace clic en la opción "Vaciar Chat"
    clear_chat_option = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//*[@id="app"]/div[1]/span[6]/div/ul/div/div/div[7]/li/div'))
    )
    clear_chat_option.click()
    time.sleep(1)

    # 3. Localiza y hace clic en el botón de confirmación "Vaciar Chat" en el modal
    confirm_clear_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//*[@id="app"]/div[1]/span[2]/div/div/div/div/div/div/div[2]/div/button[2]/div/div'))
    )
    confirm_clear_button.click()
    time.sleep(2)
    print("Chat limpiado exitosamente.")
    # --- FIN DE LA SECCIÓN DE LIMPIEZA ---

    # --- ENVIAR MENSAJE Y CAPTURAR RESPUESTA ---
    # Obtiene el mensaje del disparador de la fila actual del DataFrame
    contact_message = contact['disparadores']

    # Localiza el cuadro de texto para escribir un nuevo mensaje
    message_box = driver.find_element(By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div[2]/div/div[3]/div[1]/p')
    # Escribe el mensaje del disparador en el cuadro de texto
    message_box.send_keys(f'{contact_message}')

    # Simula la pulsación de la tecla 'Enter' para enviar el mensaje
    message_box.send_keys(Keys.ENTER)
    
    # Espera 10 segundos para que el bot tenga tiempo de responder
    time.sleep(10)

    # Captura el primer mensaje que llega como respuesta del bot
    # WebDriverWait espera hasta 10 segundos a que el elemento con el XPATH aparezca
    bot_response_element = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, '//*[@id="main"]/div[2]/div/div[2]/div[2]/div[4]/div[1]/div/div/div/div/div[1]/div[1]/div[1]/div/div/div[1]/div/span[1]/span'))
    )

    # Extrae el texto del elemento de la respuesta del bot y lo normaliza
    bot_response = bot_response_element.text.strip().lower()
    
    # Muestra los datos que se van a comparar en la consola
    print(f"Respuesta esperada: {static_expected_response}")
    print(f"Respuesta del bot: {bot_response}")
    print("----------")

    # --- LÓGICA DE VALIDACIÓN ---
    # Se inicializa el resultado de la validación
    is_approved = False
    
    # Primera validación: Compara la respuesta del bot con el contenido estático esperado.
    if bot_response == static_expected_response:
        is_approved = True
    # Segunda validación: Esta sección solo se ejecuta si la primera validación falla.
    # Comprueba el 'titulo_corto' estático como segunda opción.
    elif static_short_title:
        # Se limpia la respuesta del bot para eliminar el prefijo de menú dinámico (ej. "a. ", "b. ")
        cleaned_bot_response = bot_response
        # Verifica si el texto de la respuesta comienza con una letra, un punto y un espacio
        if len(bot_response) >= 3 and bot_response[1] == '.' and bot_response[2] == ' ':
            # Si el patrón coincide, se omite el prefijo
            cleaned_bot_response = bot_response[3:].strip()
        
        # Compara el texto limpio con el 'titulo_corto'
        if cleaned_bot_response == static_short_title:
            is_approved = True

    # Asigna el resultado de la prueba al DataFrame
    if is_approved:
        contact_df.at[index, 'Estado'] = 'aprobado'
    else:
        contact_df.at[index, 'Estado'] = 'fallido'

# Guarda el DataFrame actualizado con los resultados de las pruebas en un nuevo archivo CSV
contact_df.to_csv('CUX-QA-resultados.csv', index=False)

# Cierra el navegador de forma controlada al finalizar el script
driver.quit()
