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
    cliente_por_id_url = url_for(
        "obtener_clientes",
        id="CLI-2026-894021",
    )
    return f"""<!doctype html>
<html lang="es">
<head>
    <meta charset="utf-8">
    <title>Índice de la API</title>
    <style>
        body {{
            max-width: 760px;
            margin: 40px auto;
            padding: 0 20px;
            color: #243247;
            font: 16px/1.6 system-ui, sans-serif;
            background: #f4f7fb;
        }}
        h1, h2 {{ color: #17365d; }}
        section {{
            margin: 20px 0;
            padding: 20px 24px;
            border: 1px solid #dce5ef;
            border-radius: 10px;
            background: white;
        }}
        code, pre {{
            padding: 3px 6px;
            border-radius: 4px;
            background: #eef3f8;
        }}
        pre {{ overflow-x: auto; padding: 12px; }}
        a {{ color: #0759a5; }}
    </style>
</head>
<body>
    <h1>API de clientes</h1>
    <p>Consulta los endpoints disponibles y prueba los ejemplos directamente.</p>

    <section>
        <h2>Inicio</h2>
        <p><strong>Método:</strong> GET</p>
        <p><strong>Ruta:</strong> <code>/</code></p>
        <p>Muestra esta guía de uso.</p>
        <p><a href="{home_url}">Abrir página de inicio</a></p>
    </section>

    <section>
        <h2>Consultar clientes</h2>
        <p><strong>Método:</strong> GET</p>
        <p><strong>Ruta:</strong> <code>/clientes</code></p>
        <p>Devuelve todos los clientes.</p>
        <p><a href="{clientes_url}">Ver todos los clientes</a></p>
    </section>

    <section>
        <h2>Filtrar por ID</h2>
        <p>Usa el parámetro <code>id</code> con el identificador del cliente; no necesitas usar <code>q</code>.</p>
        <pre>GET /clientes?id=CLI-2026-894021</pre>
        <p><a href="{cliente_por_id_url}">Probar filtro por ID</a></p>
    </section>

    <section>
        <h2>Filtrar por campos</h2>
        <p>Usa <code>q</code> con filtros exactos en formato <code>campo:valor</code>. Puedes combinar varios separándolos con espacios.</p>
        <pre>GET /clientes?q=nombre:ana apellido:gómez</pre>
        <p><a href="{clientes_filtrados_url}">Probar filtro por nombre y apellido</a></p>
    </section>
</body>
</html>"""

# Definición de la ruta (/clientes) con un método GET
@app.route('/clientes', methods=['GET'])

def obtener_clientes():
    clientes = leer_archivo_json(ARCHIVO_CLIENTES)

    if "id" in request.args:
        id_cliente = request.args["id"].strip()
        if not id_cliente:
            return jsonify({"error": "El parámetro id no puede estar vacío"}), 400
        clientes = [
            cliente
            for cliente in clientes
            if str(cliente.get("id_cliente", "")).casefold() == id_cliente.casefold()
        ]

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