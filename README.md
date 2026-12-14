# Asistente de documentación con fuentes

Indexa un corpus local en SQLite FTS5 y muestra hasta tres fragmentos textuales, cada uno enlazado a su párrafo dentro del documento completo. No usa un modelo ni llama a servicios externos en ejecución.

## Requisitos

- Python 3.11 o posterior con SQLite compilado con FTS5 y módulo `venv` disponible.
- Git, navegador y Bash (Linux, macOS o WSL) o PowerShell (Windows).
- Permiso de escritura en la carpeta del proyecto y acceso a PyPI durante la instalación. No se requieren cuentas, tokens ni permisos de administrador para ejecutar la app.

## Instalación

### 1. Cloná el repositorio y entrá a la carpeta

En Bash:

```bash
git clone https://github.com/frenchita/docs-source-assistant.git
cd docs-source-assistant
```

En PowerShell:

```powershell
git clone https://github.com/frenchita/docs-source-assistant.git
cd docs-source-assistant
```

### 2. Instalá las dependencias

En Linux, macOS o WSL:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

En Windows:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 3. Construí el índice

En Linux, macOS o WSL:

```bash
.venv/bin/python index_docs.py
```

En Windows:

```powershell
.\.venv\Scripts\python.exe index_docs.py
```

Salida esperada con los documentos de ejemplo:

```text
Indexed 4 paragraphs.
```

Para indexar tus documentos, guardá archivos `.md` en `docs/` con un título de primer nivel, una línea en blanco y uno o más párrafos de texto simple separados por líneas en blanco. Usá nombres de archivo simples con letras, números y guiones. Solo se lee ese directorio, sin recorrer subdirectorios. Cada ejecución reemplaza las filas del índice, así que volvé a correr este paso después de cambiar el corpus. La vista de fuente muestra lo indexado, no lee el Markdown en vivo.

## Configuración opcional

No necesitás crear un `.env` para usar los valores por defecto. Si querés cambiar el puerto, copiá el ejemplo y editá el archivo.

En Linux, macOS o WSL:

```bash
cp .env.example .env
```

En Windows:

```powershell
Copy-Item .env.example .env
```

- `FLASK_RUN_PORT`: puerto local elegido por vos. El ejemplo usa `5000`, que también es el valor por defecto de Flask. Elegí otro puerto libre, como `5001`, si está ocupado. No es una credencial. Flask carga `.env` desde su CLI gracias al extra `dotenv`.

## Ejecución y comprobación

En Linux, macOS o WSL:

```bash
.venv/bin/python -m flask --app app run
```

En Windows:

```powershell
.\.venv\Scripts\python.exe -m flask --app app run
```

Abrí la siguiente dirección en el navegador. Si cambiaste el puerto, ajustala:

```text
http://127.0.0.1:5000/
```

Buscá:

```text
plazo reembolso
```

Resultado esperado:

```text
El plazo para pedir un reembolso es de 14 días corridos desde la compra.
Reembolsos · 1
```

La cita lleva a `/sources/reembolsos#p-1`. El primer párrafo de la fuente contiene la misma frase. La búsqueda exige que todos los términos considerados coincidan en el cuerpo de un párrafo, con un máximo de seis términos y tres resultados. Si no hay coincidencias, vas a ver `No matching passages.`. El servidor es solo para desarrollo local y no tiene autenticación.

La suite usa una base temporal y no requiere un servidor en ejecución. Corré los tests desde la carpeta del proyecto.

En Linux, macOS o WSL:

```bash
.venv/bin/python -m unittest discover -s tests -q
```

En Windows:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -q
```

La última línea esperada es:

```text
OK
```

## Estructura

```text
.
├── .env.example          # Ejemplo del puerto local.
├── .gitignore            # Excluye entorno, base generada y archivos temporales.
├── README.md             # Instalación, uso y solución de problemas.
├── app.py                # Búsqueda FTS5 y rutas de Flask.
├── docs/
│   ├── envios.md         # Ejemplo de documentación de envíos.
│   └── reembolsos.md     # Ejemplo de documentación de reembolsos.
├── index_docs.py         # Lee el corpus y reconstruye index.sqlite3.
├── requirements.txt      # Dependencias de Python.
├── templates/
│   ├── search.html       # Formulario, resultados y enlaces a párrafos.
│   └── source.html       # Vista completa del documento indexado.
└── tests/
    └── test_app.py       # Pruebas de recuperación, citas y casos sin resultado.
```

## Solución de problemas

- `RuntimeError: Index missing. Run python index_docs.py first.`: construí el índice según el paso 3 antes de levantar la app.
- `No module named flask`: instalá las dependencias con el Python de `.venv` y ejecutá la app con ese mismo intérprete.
- `sqlite3.OperationalError: no such module: fts5`: reemplazá el intérprete por una distribución de Python que use SQLite con FTS5, recreá `.venv` e instalá las dependencias de nuevo.
- `Address already in use`: liberá el puerto o cambiá `FLASK_RUN_PORT` según la sección de configuración. Reiniciá Flask y ajustá la dirección del navegador.

## Licencia

Dominio público ([The Unlicense](https://unlicense.org)). Podés usar, copiar, modificar, distribuir y vender este código, para lo que quieras, sin pedir permiso y sin nombrar al autor. Ver [LICENSE](LICENSE).

---

📖 Tutorial completo: https://danielsegovia.com/tutoriales/asistente-fuentes-propias-python/
