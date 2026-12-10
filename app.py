import json
from pathlib import Path

from flask import Flask, jsonify

# Creación de la aplicación Flask
app = Flask(__name__)

# Definición de la ruta (/clientes) con un método GET
@app.route('/clientes', methods=['GET'])

def obtener_clientes():
    ruta_archivo = Path(__file__).resolve().parent / "data" / "datos_clientes.json"
    with ruta_archivo.open(encoding="utf-8") as archivo:
        clientes = json.load(archivo)

    return jsonify(clientes)

if __name__ == '__main__':
    app.run(debug=True, port=5000)