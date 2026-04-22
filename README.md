# Emulación de Transacciones mediante Web Services (Tarea 8A)

Este proyecto implementa un sistema de emulación de transacciones financieras utilizando servicios web de tipo REST desarrollados con **Python** y **Flask**. Consta de un servidor que expone métodos para procesar pagos y compras, y un cliente de escritorio (consola) que consume dichos servicios.

## Objetivo
Comprender la creación, publicación y consumo de servicios web, simulando el flujo lógico de una transacción financiera entre un cliente y un servidor.

## Características de los Servicios
El servidor expone dos endpoints:

1.  **Pagar (`/pagar`)**: Recibe el número de tarjeta, monto, nombre del titular y CVV. En este caso, valida la disponibilidad de fondos, es decir, si el fondo del cliente es mayor al monto para  realizar el pago.
2.  **Comprar (`/comprar`)**: Recibe el ID del producto, precio unitario, cantidad y total. Valida que el cálculo del total sea correcto para autorizar la compra.

**Nota:** Usando un diccionario de Python se simula una base de datos para guardar los datos del cliente (número de tarjeta, nombre del titular y fondos).

## Requisitos
* Python 3.x
* Librerias: Flask y Requests 

## Instrucciones

### 1. Instalar las dependencias
Instala las librerias Flask y Requests:
```bash
pip install flask requests
```
### 2. Iniciar el servidor
Ejecuta el script del servidor para levantar la API en `http://localhost:5000`:
```bash
python3 servidor_transacciones.py
```
![Servidor en ejecución](assets/servidor.png)

### 3. Ejecuta el cliente
En una terminal aparte, ejecuta el cliente para realizar las pruebas con los valores definidos en la tarea:
```bash
python3 cliente_transacciones.py
```
![Resultados de cliente](assets/cliente.png)

## Pruebas realizadas
Se validaron los siguientes escenarios de prueba según la guía de la actividad:
* Pagar: `Pagar(123456789, 1000, "Juan Perez", 456)` -> Retorna True (Transacción Exitosa).
* Comprar: `Comprar(101, 250, 4, 1000)` -> Retorna True (Compra Exitosa).
