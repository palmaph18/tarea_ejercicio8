import requests

URL_BASE = "http://localhost:5000"

def prueba_pagar():
    print("\n--- Evaluando Web Service: Pagar ---")
    url = f"{URL_BASE}/pagar"
    
    # Valores de prueba: Pagar(123456789, 1000, "Juan Perez", 456)
    payload = {
        "numero_tarjeta": 123456789,
        "monto": 1000,
        "nombre": "Juan Perez",
        "codigo_CVV": 456
    }
    
    try:
        respuesta = requests.post(url, json=payload)
        
        if respuesta.status_code == 200:
            datos = respuesta.json()
            # Validamos el boolean que retorna el servicio web
            if datos.get("exito") is True:
                print("TRANSACCIÓN EXITOSA")
            else:
                print("FALLÓ LA TRANSACCIÓN")
        else:
            print(f"Error HTTP del servidor: {respuesta.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("Error: No se pudo establecer conexión con el servidor web.")

def prueba_comprar():
    print("\n--- Evaluando Web Service: Comprar ---")
    url = f"{URL_BASE}/comprar"
    
    # Valores de prueba: Comprar(101, 250, 4, 1000)
    payload = {
        "id_producto": 101,
        "precio": 250,
        "numero_productos": 4,
        "total": 1000
    }
    
    try:
        respuesta = requests.post(url, json=payload)
        
        if respuesta.status_code == 200:
            datos = respuesta.json()
            # Validamos el boolean que retorna el servicio web
            if datos.get("exito") is True:
                print("COMPRA EXITOSA")
            else:
                print("FALLÓ LA COMPRA")
        else:
            print(f"Error HTTP del servidor: {respuesta.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("Error: No se pudo conectar al servidor.")

if __name__ == "__main__":
    prueba_pagar()
    prueba_comprar()