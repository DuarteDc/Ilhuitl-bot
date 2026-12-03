#!/usr/bin/env python3
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

url = "https://docs.google.com/forms/d/e/1FAIpQLSd35qWfmDGOJq6c-2szVD8M2egc20tZnmjtndABaLoe1_-uyg/viewform?fbzx=-4631645369598980089"

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")
# options.add_argument("--headless")  # descomenta si quieres modo headless

# Número de veces que quieres enviar
veces = 1000

for i in range(veces):
    print(f"\n🔁 Iteración {i+1}/{veces}")
    driver = webdriver.Chrome(options=options)
    wait = WebDriverWait(driver, 20)

    try:
        print("🌐 Abriendo formulario...")
        driver.get(url)

        # Espera al contenedor principal
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div[role='list']")))

        # Selecciona la opción por aria-label
        opcion = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//div[@role='radio' and @aria-label='Área: Dirección General de Recursos Materiales, Servicios y Obra Pública (Sistemas de Nómina)                                   Participante: Héctor Gabriel Serralde Valencia']")
            )
        )
        driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", opcion)
        time.sleep(0.5)
        opcion.click()
        print("✅ Opción seleccionada")

        # Botón enviar
        boton_enviar = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//div[@role='button' and .//span[text()='Enviar']]"))
        )
        driver.execute_script("arguments[0].scrollIntoView({behavior: 'smooth', block: 'center'});", boton_enviar)
        time.sleep(0.5)
        boton_enviar.click()
        print("✅ Formulario enviado")

        # Espera breve antes de la siguiente iteración
        time.sleep(2)

    finally:
        driver.quit()
