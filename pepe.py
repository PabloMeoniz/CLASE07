"""
from selenium import webdriver
import time

driver = webdriver.Chrome() # 
driver.get("https://www.google.com")
print("Titulo:", driver.title)
time.sleep(5)
driver.quit()
"""
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By # LLAMAR A LOS SELECTORES
from selenium.webdriver.common.keys import Keys # PASAR DATOS
from selenium.webdriver.chrome.service import Service
import time

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.get("https://www.duckduckgo.com")
time.sleep(5)


buscar = "Selenium python"
cuadro_buscar = driver.find_element(By.NAME, "q") # LOCALIZAR EL CUADRO DE BUSQUEDA
cuadro_buscar.send_keys(buscar) # PASAR EL TEXTO AL CUADRO DE BUSQUEDA
time.sleep(7)
cuadro_buscar.send_keys(Keys.RETURN) # SIMULAR PULSAR ENTER

driver.save_screenshot("busqueda_selenium.png") # CAPTURAR PANTALLA
time.sleep(7)

primer_result = driver.find_element(By.CLASS_NAME, "EKtkFWMYpwzMKOYr0GYm") # LOCALIZAR EL PRIMER RESULTADO
url_result= primer_result.get_attribute("href") # OBTENER LA URL DEL PRIMER RESULTADO
primer_result.click() # HACER CLIC EN EL PRIMER RESULTADO

time.sleep(7)
