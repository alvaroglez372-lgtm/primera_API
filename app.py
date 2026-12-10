from flask import Flask

# Creación de la aplicación Flask
app = Flask(__name__)

# Definición de la ruta raíz (/) con el método GET
@app.route('/', methods=['GET'])
def hello_world():
    return "Hello world!", 200

# Ejecución del servidor local de desarrollo
if __name__ == '__main__':
    app.run(debug=True, port=5000)