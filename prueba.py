import time
import os
from selenium import webdriver as wd
from selenium.webdriver.common.by import By

# INGRESO A LA PAGINA
driver = wd.Edge()

# RUTA DE LA PAGINA
file_path = 'https://prueba1.torvalsoft.com/'
driver.get(file_path)
time.sleep(3)

# CREACION DE CLIENTES

cedula_input = driver.find_element(By.ID, 'clienteCedula')
nombre_input = driver.find_element(By.ID, 'clienteNombre')
apellido_input = driver.find_element(By.ID, 'clienteApellido')
correo_input = driver.find_element(By.ID, 'clienteCorreo')
telefono_input = driver.find_element(By.ID, 'clienteTelefono')


# AGREGAR CLIENTE DE PRUEBA
btnAgregar = driver.find_element(By.XPATH, "//button[text()='Agregar Cliente']")

# CLIENTE SELECCIONADO PARA INGRESAR
cedula_input.send_keys('1850277888')
time.sleep(1)
nombre_input.send_keys('ARACELLY')
time.sleep(1)
apellido_input.send_keys('GUANGASI')
time.sleep(1)
correo_input.send_keys('araguangasig@gmail.com')
time.sleep(1)
telefono_input.send_keys('0981644051')
time.sleep(1)
btnAgregar.click()
time.sleep(2)


# MODIFICAR CLIENTE
obtener_cliente = driver.find_element(By.XPATH, "//strong")
if obtener_cliente.text == "ARACELLY GUANGASI":
    btnEditar = driver.find_element(By.CLASS_NAME, 'edit').click()
    time.sleep(1)

nombre_input.clear()
time.sleep(1)
apellido_input.clear()
time.sleep(1)
correo_input.clear()
time.sleep(1)
telefono_input.clear()
time.sleep(1)

#AGREGAR LOS NUEVOS VALORES 
nombre_input.send_keys('ANGELES')
time.sleep(1)
apellido_input.send_keys('GUANANGA')
time.sleep(1)
correo_input.send_keys('araguangasig@gmail.com')
time.sleep(1)
telefono_input.send_keys('0981644051')
time.sleep(1)
btnAgregar.click()
time.sleep(2)


#GUARDAR LOS NUEVOS VALORES
btnAgregar = driver.find_element(By.XPATH, "//button[text()='Agregar Cliente']")

#ELIMINAR UN CLIENTE 

obtener_editado = driver.find_element(By.XPATH, "//strong")
if obtener_editado.text == "ANGELES GUANANGA":
    driver.find_element(By.CLASS_NAME, 'delete').click()
    time.sleep(2)

# CREACIÓN DE UNA CUENTA 

nav_cuentas = driver.find_element(By.ID, "_cuentas").click()
time.sleep(2)
# Abrir formulario para agregar cuenta (se usa el botón con onclick más abajo)
time.sleep(1)



# CREACIÓN DE UNA CUENTA CORRIENTE
seleccionar_cuenta = driver.find_element(By.XPATH, "//option[@value='Corriente']").click()
time.sleep(1)
btnAgregar_cuenta = driver.find_element(By.XPATH, "//button[@onclick='agregarCuenta()']").click()
time.sleep(1)

#DEPOSITO DEL 18-06-2025

nav_cuentas = driver.find_element(By.XPATH, "//button[text()='Depósitos']").click()
time.sleep(1)
input_fecha = driver.find_element(By.ID, "depositoFecha")
time.sleep(1)
input_fecha.send_keys("18-06-2025")
time.sleep(1)

monto = driver.find_element(By.ID, "depositoMonto")
monto.send_keys("111")
time.sleep(1)

btnAgregar_deposito = driver.find_element(By.XPATH, "//button[text()='Agregar Depósito']").click()
time.sleep(1)


# Realizar un depósito 
input_fecha.clear()
time.sleep(1)
input_fecha.send_keys("18-06-2025")
time.sleep(1)
monto.clear()
time.sleep(1)
monto.send_keys("500")
time.sleep(1)
btnAgregar_deposito = driver.find_element(By.XPATH, "//button[text()='Agregar Depósito']").click()
time.sleep(3)

# EliMINAR DEPOSITO
cards = driver.find_elements(By.CLASS_NAME, "card")

for card in cards:
    if "2025-11-11" in card.text:
        btnEliminar = card.find_element(By.XPATH, ".//button[text()='Eliminar']")
        btnEliminar.click()
        print("Depósito eliminado correctamente")
        break
else:
    print("No se encontró el depósito con la fecha indicada")
time.sleep(3)

# CERRAR NAVEGADOR
time.sleep(1)
driver.quit()






