from flask import Flask, jsonify, request

app = Flask(__name__)

# Diccionario para simular una base de datos de tarjetas y sus fondos
tarjetas_db = {
    "123456789": {"titular": "Juan Perez", "fondos": 5000.0}
}

@app.route("/pagar", methods=["POST"])
def procesar_pago():
    datos = request.get_json()
    
    # Extracción de parámetros
    tarjeta = str(datos.get("numero_tarjeta"))
    monto = float(datos.get("monto", 0))
    nombre = datos.get("nombre")
    cvv = datos.get("codigo_CVV")
    
    # Lógica de simulación: Verificar si hay fondos suficientes
    if tarjeta in tarjetas_db:
        if tarjetas_db[tarjeta]["fondos"] >= monto:
            # Retorna true si la transacción fue exitosa
            return jsonify({"exito": True})
        else:
            # Retorna false si no cuenta con fondos
            return jsonify({"exito": False})
    else:
        # Si la tarjeta no está en la DB simulada, la rechazamos
        return jsonify({"exito": False})

@app.route("/comprar", methods=["POST"])
def procesar_compra():
    """
    boolean Comprar(id_producto, precio, numero_productos, total)
    """
    datos = request.get_json()
    
    # Extracción de parámetros
    id_producto = datos.get("id_producto")
    precio = float(datos.get("precio", 0))
    cantidad = int(datos.get("numero_productos", 0))
    total_esperado = float(datos.get("total", 0))
    
    # Lógica de simulación: Validar que el total coincida con precio * cantidad
    if (precio * cantidad) == total_esperado:
        # Retorna true si la compra fue exitosa
        return jsonify({"exito": True})
    else:
        # Retorna false en caso contrario
        return jsonify({"exito": False})

if __name__ == "__main__":
    # Ejecutamos el servidor en el puerto 5000
    app.run(port=5000, debug=True)