# API REST de clientes

API REST sencilla creada con Flask para consultar un conjunto de datos de clientes en formato JSON. Permite obtener la colección completa, buscar por identificador y filtrar por campos, incluidos los que están dentro de objetos o listas anidados.

Los datos se leen desde `data/datos_clientes.json`. El proyecto incluye 10 registros de ejemplo.

## Requisitos

- Python 3
- `pip`

## Instalación y ejecución

Clona el repositorio y entra en su directorio:

```bash
git clone https://github.com/alvaroglez372-lgtm/primera_API.git
cd primera_API
```

Crea y activa un entorno virtual. En Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

En macOS o Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Instala las dependencias e inicia la aplicación:

```bash
python -m pip install -r requirements.txt
python app.py
```

La API estará disponible en **http://127.0.0.1:5000**. Abre esa dirección en el navegador para ver la guía de uso integrada, o consulta directamente los endpoints de abajo. La aplicación se inicia en modo de depuración (`debug=True`), por lo que está pensada para desarrollo local.

## Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| `GET` | `/` | Muestra una página HTML con la guía y ejemplos de los endpoints. |
| `GET` | `/clientes` | Devuelve todos los clientes como JSON. |
| `GET` | `/clientes?id=<id>` | Devuelve los clientes cuyo `id_cliente` coincide con el identificador. |
| `GET` | `/clientes?q=<filtros>` | Filtra por uno o varios campos con el formato `campo:valor`. |

### Ejemplos

Con el servidor ejecutándose localmente, puedes abrir estas direcciones en el navegador o probarlas con `curl`:

```bash
# Obtener todos los clientes
curl http://127.0.0.1:5000/clientes

# Buscar por identificador
curl "http://127.0.0.1:5000/clientes?id=<ID_CLIENTE>"

# Filtrar por varios campos exactos
curl --get --data-urlencode "q=nombre:<NOMBRE> apellido:<APELLIDO>" \
  http://127.0.0.1:5000/clientes
```

Sustituye `<ID_CLIENTE>`, `<NOMBRE>` y `<APELLIDO>` por valores que existan en tus datos.

Los filtros de `q` distinguen entre nombres de campos y valores sin diferenciar mayúsculas de minúsculas, pero la comparación de valores es exacta. Se pueden combinar varios filtros separándolos con espacios; todos deben coincidir. La búsqueda recorre campos dentro de objetos y listas anidados.

Si se proporciona `id` y `q` a la vez, se aplican ambos filtros. Si la consulta es válida pero no hay coincidencias, la respuesta es una lista JSON vacía (`[]`). Los parámetros de filtro no válidos devuelven un objeto JSON con una descripción del error y el estado HTTP `400`.

## Acceso desde otras aplicaciones

Mientras la aplicación esté ejecutándose, las peticiones pueden dirigirse a `http://127.0.0.1:5000` desde el mismo equipo. Para acceder desde otros equipos o desde Internet, hay que desplegar la aplicación en un servicio de hosting y usar la URL que este proporcione. Este repositorio no configura una instancia pública desplegada.
