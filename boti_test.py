# Importa las librerías necesarias
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time
import re
import emoji
import unicodedata

# Configuración del driver de Chrome para Selenium
options = webdriver.ChromeOptions()
# Añade el path del perfil de Chrome para que no necesites escanear el QR cada vez C:\Users\23939710019\AppData\Local\Google\Chrome\User Data\Profile 8
options.add_argument("user-data-dir=C:\\Users\\23939710019\\AppData\\Local\\Google\\Chrome\\User Data\\Profile 8")
options.add_argument("--log-level=3")
# Inicializa el driver de Chrome con las opciones configuradas
driver = webdriver.Chrome(options=options)

# Abre la página de WhatsApp Web y espera a que cargue

# Abrir WhatsApp Web y SharePoint en dos pestañas al inicio

driver.get('https://web.whatsapp.com/')
driver.execute_script("window.open('https://gcaba.sharepoint.com/sites/SSCIUI_DGCDI-Canal_Boti/Documentos%20compartidos/Forms/AllItems.aspx?id=%2Fsites%2FSSCIUI%5FDGCDI%2DCanal%5FBoti%2FDocumentos%20compartidos%2FBoti%2FCHATBOT%202025%2F01%2E%20Flujos%20de%20Contenido&viewid=d58eeba9%2D32b0%2D4814%2Dbcfc%2De4c83258aba0&newTargetListUrl=%2Fsites%2FSSCIUI%5FDGCDI%2DCanal%5FBoti%2FDocumentos%20compartidos&viewpath=%2Fsites%2FSSCIUI%5FDGCDI%2DCanal%5FBoti%2FDocumentos%20compartidos%2FForms%2FAllItems%2Easpx&view=7', '_blank');")
# Volver a la pestaña principal de WhatsApp antes de iniciar el test
driver.switch_to.window(driver.window_handles[0])

# Espera explícita hasta que el panel lateral esté presente (máx 60 segundos)
WebDriverWait(driver, 60).until(
    EC.presence_of_element_located((By.ID, "side"))
)

# Lee el archivo CSV con todos los datos de prueba
contact_df = pd.read_csv('lista_dispas_cux.csv')

# Define el nombre del contacto (el chatbot) para las pruebas
contact_name = "Buenos Aires Ciudad"

# Crear una lista para almacenar los resultados detallados
resultados_detallados = []

# Función para limpiar el chat
def limpiar_chat():
    try:
        print("Limpiando el chat...")
        
        # 1. Localiza y hace clic en el botón de los 3 puntos (menú del chat)
        three_dots_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, '//*[@id="main"]/header/div[3]/div/div[2]/div/span/div/div/div[1]/div[1]/span'))
        )
        three_dots_button.click()
        time.sleep(1)

        # 2. Localiza y hace clic en la opción "Vaciar Chat"
        clear_chat_option = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, '//*[@id="app"]/div[1]/div/span[6]/div/ul/div/div/div[8]/li/div/span'))
        )
        clear_chat_option.click()
        time.sleep(1)

        # 3. Localiza y hace clic en el botón de confirmación "Vaciar Chat" en el modal
        confirm_clear_button = WebDriverWait(driver, 60).until(
            EC.element_to_be_clickable((By.XPATH, '//*[@id="app"]/div[1]/div/span[2]/div/div/div/div/div/div/div[2]/div/div[2]/div/div[1]/div/span'))
        )
        confirm_clear_button.click()
        time.sleep(2)
        print("Chat limpiado exitosamente.")
        return True
    except Exception as e:
        print(f"Error al limpiar el chat: {str(e)}")
        return False

# Función para enviar mensaje y obtener respuesta
def enviar_mensaje_y_obtener_respuesta(mensaje):
    try:
        # Localiza el cuadro de texto para escribir un nuevo mensaje
        message_box = driver.find_element(By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div[2]/div/div[3]/div[1]/p')
        message_box.clear()
        message_box.send_keys(Keys.ENTER)
        message_box.send_keys(mensaje)
        message_box.send_keys(Keys.ENTER)
        
        # Espera 10 segundos para que el bot responda
        time.sleep(15)

        # Captura la respuesta del bot
        bot_response_element = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, '//*[@id="main"]/div[2]/div/div/div[2]/div[2]/div[5]/div[1]/div/div/div/div/div[1]/div[1]/div[1]/div/div[1]/div/span[1]'))
        )

        return bot_response_element.text.strip()
    except Exception as e:
        print(f"Error al enviar mensaje o capturar respuesta: {str(e)}")
        return None
#enviar comandos
def comandos():
    try:
        while True:
            # Localiza el cuadro de texto para escribir un nuevo mensaje
            message_box = driver.find_element(By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div[2]/div/div[3]/div[1]/p')
            message_box.clear()
            message_box.send_keys(Keys.ENTER)
            message_box.send_keys("@reset_user")
            message_box.send_keys(Keys.ENTER)
            message_box = driver.find_element(By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div[2]/div/div[3]/div[1]/p')
            message_box.clear()
            message_box.send_keys(Keys.ENTER)
            message_box.send_keys("@clean")
            message_box.send_keys(Keys.ENTER)
            # Captura la respuesta del bot
            bot_response_element = WebDriverWait(driver, 15).until(
                EC.presence_of_element_located((By.XPATH, '//*[@id="main"]/div[2]/div/div/div[2]/div[2]/div[5]/div/div/div/div/div/div[1]/div[1]/div[1]/div/div[1]/div/span[1]'))
            )
            respuesta = bot_response_element.text.strip()
            if normalizar_texto(respuesta) == ".":
                return respuesta
            else:
                print(f"Respuesta tras comandos: '{respuesta}'. Reintentando...")
                # Repite el envío de comandos
                continue
    except Exception as e:
        print(f"Error al enviar comando o capturar respuesta: {str(e)}")
        return None

# Función para normalizar texto para comparación
def normalizar_texto(texto):
    if pd.isna(texto):
        return ""
    return str(texto).strip().lower()

# Función para limpiar respuesta del bot (eliminar prefijos como "a. ", "b. ")
def limpiar_respuesta_bot(respuesta):
    respuesta_normalizada = normalizar_texto(respuesta)
    # Elimina cualquier hora en formato hh:mm en cualquier parte del texto
    respuesta_normalizada = re.sub(r'\b\d{1,2}:\d{2}\b', '', respuesta_normalizada)
    # Elimina saltos de línea y espacios extra
    respuesta_normalizada = respuesta_normalizada.replace('\n', ' ').strip()
    # Elimina prefijos como "a. ", "b. "
    if len(respuesta_normalizada) >= 3 and respuesta_normalizada[1] == '.' and respuesta_normalizada[2] == ' ':
        respuesta_normalizada = respuesta_normalizada[3:].strip()
    return respuesta_normalizada

# Función para parsear disparadores (separados por ;)
def parsear_disparadores(disparadores_string):
    if pd.isna(disparadores_string):
        return []
    
    # Divide por ; y limpia cada disparador
    disparadores = [disp.strip() for disp in str(disparadores_string).split(';')]
    # Filtra disparadores vacíos
    return [disp for disp in disparadores if disp]

# Función para limpiar texto (eliminar emoticones y asteriscos)
def limpiar_texto(texto):
    if pd.isna(texto):
        return ""
    # Elimina emoticones
    texto = emoji.replace_emoji(str(texto), replace='')
    # Elimina asteriscos
    texto = texto.replace('*', '')
    # Normaliza
    return texto.strip().lower()

# Función para limpiar y normalizar espacios y caracteres unicode
def limpiar_espacios_y_unicode(texto):
    # Normaliza unicode, elimina espacios extra y convierte a minúsculas
    texto = unicodedata.normalize("NFKC", texto)
    texto = ' '.join(texto.split())
    return texto.strip().lower()

# --- PASOS INICIALES PARA ENCONTRAR Y SELECCIONAR EL CHAT ---
search_bar = driver.find_element(By.XPATH, '//*[@id="side"]/div[1]/div/div[2]/div/div/div[1]')
search_bar.clear()
search_bar.send_keys(contact_name)

contact_element = driver.find_element(By.XPATH, f'//*[@title="{contact_name}"]')
contact_element.click()
time.sleep(2)

# --- INICIO DEL CICLO PRINCIPAL DE PRUEBAS ---
print("Iniciando pruebas automatizadas...")
print("=" * 60)

for index, row in contact_df.iterrows():
    rulname = limpiar_texto(row['rulname'])
    titulo_corto = limpiar_texto(row['titulo_corto'])
    disparadores_string = limpiar_texto(row['disparador'])
    respuesta_esperada = limpiar_texto(row['respuesta_esperada'])
    
    # Parsear los disparadores
    disparadores = parsear_disparadores(disparadores_string)
    
    print(f"\nProbando {rulname}:")
    print(f"Título corto: {titulo_corto}")
    print(f"Respuesta esperada: {respuesta_esperada}")
    print(f"Disparadores: {disparadores}")
    print("-" * 40)
    
    # Probar cada disparador individualmente
    for i, disparador in enumerate(disparadores):
        # Limpiar el chat antes de cada prueba
        if not limpiar_chat():
            continue
    # Enviar comando @clean para asegurar estado inicial
        comandos()
    #limpiar_chat() despues de los comnados
        limpiar_chat()
        
        print(f"  Probando disparador {i+1}: '{disparador}'")
        
        # Enviar mensaje y obtener respuesta
        respuesta_bot = enviar_mensaje_y_obtener_respuesta(disparador)
        
        if respuesta_bot is None:
            resultado = {
                'rulname': rulname,
                'titulo_corto': row['titulo_corto'],
                'disparador': disparador,
                'respuesta_esperada': row['respuesta_esperada'],
                'respuesta_bot': 'ERROR - No se pudo obtener respuesta',
                'estado': 'ERROR',
                'observaciones': 'Error técnico al obtener respuesta del bot'
            }
            resultados_detallados.append(resultado)
            continue
        
        # Normalizar la respuesta del bot
        respuesta_bot_normalizada = normalizar_texto(respuesta_bot)
        respuesta_bot_limpia = limpiar_respuesta_bot(respuesta_bot)
        respuesta_esperada = normalizar_texto(respuesta_esperada)
        
        # Limpiar y normalizar espacios y caracteres unicode
        respuesta_bot_limpia = limpiar_espacios_y_unicode(respuesta_bot_limpia)
        respuesta_esperada = limpiar_espacios_y_unicode(respuesta_esperada)
        print(f"    R. Esperada: '{respuesta_esperada}'")
        print(f"    R. Recibida: '{respuesta_bot_limpia}'") # Mostrar la respuesta limpia
       
        
        # Lógica de validación
        estado = 'FALLIDO'
        observaciones = ''
        
        # Primera validación: Respuesta esperada exacta
        if respuesta_bot_limpia == respuesta_esperada:
            estado = 'APROBADO'
            observaciones = 'Match directo'
        # Segunda validación: Respuesta contiene el título corto (menú dinámico)
        elif titulo_corto in respuesta_bot_limpia:
            estado = 'APROBADO'
            observaciones = 'Menú dinámico'
        # Tercera validación: ¿La respuesta coincide con la respuesta esperada de otro caso?
        else:
            match_rulname = None
            for idx, row_check in contact_df.iterrows():
                otra_respuesta = limpiar_espacios_y_unicode(limpiar_texto(row_check['respuesta_esperada']))
                if respuesta_bot_limpia == otra_respuesta:
                    match_rulname = limpiar_texto(row_check['rulname'])
                    break
            if match_rulname:
                estado = 'DESAPROBADO'
                observaciones = f'Muestra: {match_rulname}'
            else:
                estado = 'FALLIDO'

                # Cambiar a la pestaña de SharePoint (siempre la segunda)
                sharepoint_url = "https://gcaba.sharepoint.com/sites/SSCIUI_DGCDI-Canal_Boti/Documentos%20compartidos/Forms/AllItems.aspx?id=%2Fsites%2FSSCIUI%5FDGCDI%2DCanal%5FBoti%2FDocumentos%20compartidos%2FBoti%2FCHATBOT%202025%2F01%2E%20Flujos%20de%20Contenido&viewid=d58eeba9%2D32b0%2D4814%2Dbcfc%2De4c83258aba0&newTargetListUrl=%2Fsites%2FSSCIUI%5FDGCDI%2DCanal%5FBoti%2FDocumentos%20compartidos&viewpath=%2Fsites%2FSSCIUI%5FDGCDI%2DCanal%5FBoti%2FDocumentos%20compartidos%2FForms%2FAllItems%2Easpx&view=7"
                driver.switch_to.window(driver.window_handles[1])

                # Esperar a que el buscador esté presente
                try:
                    buscador = WebDriverWait(driver, 20).until(
                        EC.presence_of_element_located((By.XPATH, '//*[@id="sbcId"]/form/input'))
                    )
                    buscador.click()
                    # Limpiar el buscador completamente (seleccionar todo y borrar)
                    buscador.send_keys(Keys.CONTROL, 'a')
                    buscador.send_keys(Keys.BACKSPACE)
                    buscador.clear()
                    # Copiar el texto al portapapeles y pegar con Ctrl+V
                    import pyperclip
                    pyperclip.copy(limpiar_respuesta_bot(respuesta_bot))
                    buscador.send_keys(Keys.CONTROL, 'v')
                    time.sleep(5)
                    # No presionar Enter, solo esperar a que aparezca la etiqueta rulname
                    rulname_element = WebDriverWait(driver, 20).until(
                        EC.presence_of_element_located((By.XPATH, '/html/body/div[1]/div/div/div[1]/div/div[1]/div[2]/div/div/div/div/div/div[2]/div/div/div/form/div/span/div/ul/li[2]/div/div/a/div[2]/div/span[1]/span'))
                    )
                    rulname_sharepoint = rulname_element.text.strip()
                except Exception as e:
                    rulname_sharepoint = f"No se pudo obtener rulname: {str(e)}"

                # Volver a la pestaña principal de WhatsApp
                driver.switch_to.window(driver.window_handles[0])

                observaciones = (
                    f"Rulname SharePoint: '{rulname_sharepoint}'"
                )
        
        # Guardar resultado en el orden solicitado
        resultado = {
            'rulname': rulname,
            'estado': estado,
            'observaciones': observaciones,
            #'titulo_corto': titulo_corto,
            'disparador': disparador,
            #'respuesta_esperada': respuesta_esperada,  # versión limpia
            #'respuesta_bot': respuesta_bot_limpia       # versión limpia
        }
        resultados_detallados.append(resultado)
        
        print(f"    Estado: {estado}")
        print(f"    Observaciones: {observaciones}")

# Crear DataFrame con los resultados
df_resultados = pd.DataFrame(resultados_detallados)

# Guardar resultados en CSV
df_resultados.to_csv('resultados_test_ dispas.csv', index=False, encoding='utf-8')

# Mostrar resumen final
print("\n" + "=" * 60)
print("RESUMEN DE PRUEBAS COMPLETADAS")
print("=" * 60)

total_pruebas = len(resultados_detallados)
aprobadas = len(df_resultados[df_resultados['estado'] == 'APROBADO'])
desaprobadas = len(df_resultados[df_resultados['estado'] == 'DESAPROBADO'])
fallidas = len(df_resultados[df_resultados['estado'] == 'FALLIDO'])
errores = len(df_resultados[df_resultados['estado'] == 'ERROR'])

print(f"Total de pruebas: {total_pruebas}")
print(f"Aprobadas: {aprobadas} ({(aprobadas/total_pruebas)*100:.1f}%)")
print(f"Desaprobadas: {desaprobadas} ({(desaprobadas/total_pruebas)*100:.1f}%)")
print(f"Fallidas: {fallidas} ({(fallidas/total_pruebas)*100:.1f}%)")
print(f"Errores: {errores} ({(errores/total_pruebas)*100:.1f}%)")

print(f"\nResultados guardados en: 'resultados_test_ dispas.csv'")

# Mostrar casos aprobados
if aprobadas > 0:
    print(f"\n--- CASOS APROBADOS ---")
    casos_aprobados = df_resultados[df_resultados['estado'] == 'APROBADO']
    for _, caso in casos_aprobados.iterrows():
        print(f"• {caso['rulname']} - {caso['observaciones']} - Disparador: '{caso['disparador']}'")

# Mostrar casos desaprobados
if desaprobadas > 0:
    print(f"\n--- CASOS DESAPROBADOS ---")
    casos_desaprobados = df_resultados[df_resultados['estado'] == 'DESAPROBADO']
    for _, caso in casos_desaprobados.iterrows():
        print(f"• {caso['rulname']} - {caso['observaciones']} - Disparador: '{caso['disparador']}'")

# Mostrar casos fallidos
if fallidas > 0:
    print(f"\n--- CASOS FALLIDOS PARA REVISIÓN ---")
    casos_fallidos = df_resultados[df_resultados['estado'] == 'FALLIDO']
    for _, caso in casos_fallidos.iterrows():
        print(f"• {caso['rulname']} - {caso['observaciones']} - Disparador: '{caso['disparador']}'")

# Cierra el navegador
driver.quit()
print("Pruebas completadas y navegador cerrado.")

