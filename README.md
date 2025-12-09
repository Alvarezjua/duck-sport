
# Duck Sport - Proyecto Formativo (Flask + SQL)

Este proyecto implementa un sitio web de ropa deportiva **Duck Sport** desarrollado con **Flask (Python)**.
Cumple los lineamientos del documento `LINEAMIENTO_PI.docx`: uso de Flask, plantillas Jinja, CRUD, interacción con base de datos SQL, formularios y autenticación.

## Estructura
- `app.py` - aplicación Flask principal
- `models.py` - modelos SQLAlchemy (User, Category, Product)
- `templates/` - plantillas Jinja2
- `static/` - CSS e imágenes
- `dump.sql` - esquema de base de datos MySQL
- `requirements.txt` - dependencias

## Bases de datos
Por defecto la app usa SQLite para desarrollo. Para conectar MySQL, exporta la variable de entorno MYSQL_URL:
```
export MYSQL_URL='mysql://user:password@host/dbname'
```

## Ejecutar (local)
1. Crear entorno virtual e instalar dependencias:
   ```
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
2. Ejecutar:
   ```
   python app.py
   ```
3. Abrir `http://127.0.0.1:5000`

## Manual de Usuario
Incluido en `Manual_Usuario.docx`.

