import json
from pathlib import Path

from flask import Flask, jsonify, request, url_for

# Creación de la aplicación Flask
app = Flask(__name__)

ARCHIVO_CLIENTES = Path(__file__).resolve().parent / "data" / "datos_clientes.json"


def leer_archivo_json(ruta_archivo):
    with ruta_archivo.open(encoding="utf-8") as archivo:
        return json.load(archivo)


# Índice de endpoints disponibles
@app.route('/', methods=['GET'])
def home():
    home_url = url_for("home")
    clientes_url = url_for("obtener_clientes")
    clientes_filtrados_url = url_for(
        "obtener_clientes",
        q="nombre:ana apellido:gómez",
    )
    return f"""<!doctype html>
<html lang="es">
<head>
    <meta charset="utf-8">
    <title>Índice de la API</title>
</head>
<body>
    <h1>Índice de endpoints de la API</h1>
    <table>
        <thead>
            <tr>
                <th>Método</th>
                <th>Descripción</th>
                <th>Ruta</th>
                <th>Ejemplo de uso</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td>GET</td>
                <td>Mostrar el índice de endpoints disponibles</td>
                <td>/</td>
                <td><a href="{home_url}">{home_url}</a></td>
            </tr>
            <tr>
                <td>GET</td>
                <td>Obtener clientes, opcionalmente filtrados</td>
                <td>/clientes</td>
                <td>
                    <a href="{clientes_url}">{clientes_url}</a><br>
                    <a href="{clientes_filtrados_url}">/clientes?q=nombre:ana+apellido:gómez</a>
                </td>
            </tr>
        </tbody>
    </table>
</body>
</html>"""

# Definición de la ruta (/clientes) con un método GET
@app.route('/clientes', methods=['GET'])

def obtener_clientes():
    clientes = leer_archivo_json(ARCHIVO_CLIENTES)

    if "q" in request.args:
        filtros = []
        for filtro in request.args["q"].split():
            if ":" not in filtro:
                return jsonify({"error": "Cada filtro debe tener el formato clave:valor"}), 400

            clave, valor = filtro.split(":", 1)
            if not clave or not valor:
                return jsonify({"error": "Cada filtro debe incluir una clave y un valor"}), 400
            filtros.append((clave.casefold(), valor.casefold()))

        if not filtros:
            return jsonify({"error": "El parámetro q debe incluir al menos un filtro"}), 400

        def campos_cliente(cliente):
            if isinstance(cliente, dict):
                for clave, valor in cliente.items():
                    if isinstance(valor, dict):
                        yield from campos_cliente(valor)
                    elif isinstance(valor, list):
                        for elemento in valor:
                            if isinstance(elemento, (dict, list)):
                                yield from campos_cliente(elemento)
                            else:
                                yield clave, elemento
                    else:
                        yield clave, valor
            elif isinstance(cliente, list):
                for elemento in cliente:
                    yield from campos_cliente(elemento)

        clientes = [
            cliente
            for cliente in clientes
            if all(
                any(
                    clave.casefold() == clave_filtro
                    and str(valor).casefold() == valor_filtro
                    for clave, valor in campos_cliente(cliente)
                )
                for clave_filtro, valor_filtro in filtros
            )
        ]

    return jsonify(clientes)

if __name__ == '__main__':
    app.run(debug=True, port=5000)