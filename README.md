# Proyecto Final (MVP)

Web de gestión de restaurante, creada como MVP para un trabajo académico grupal.

## Desarrollado por

Jazmin Benitez y Luciano Pardo

## Funcionalidades principales

La aplicación tiene dos tipos de cuenta: **clientes** y **empleados**. Al iniciar sesión se busca primero entre los empleados y después entre los clientes.

### Clientes

- Registro de cuenta e inicio de sesión
- Página de inicio con el menú del restaurante
- Perfil: ver y editar nombre, apellido, dirección, celular y email
- Reservas de mesa (fecha, número de personas y comentario), con un máximo de 3 por cliente
- Página "Mis reservas" con el listado de reservas hechas

### Administrador

Solo los empleados con rol `Administrador` entran al panel de administración, que tiene tres secciones:

- **Empleados:** alta, listado, edición y baja (CRUD), con rol `Empleado` o `Administrador`
- **Inventario:** CRUD de insumos, con filtro por categoría (Bebidas, Frutas, Verduras, Lácteos, Carnes, Huevos, Utensilios, Limpieza y Otros)
- **Reportes de ventas:** gráfico de barras con el monto vendido por mes

Los empleados con rol `Empleado` todavía no tienen una pantalla propia.

## Tecnologías utilizadas

- **Backend:** Python + Flask
- **Base de datos:** MySQL
- **ORM:** SQLAlchemy (Flask-SQLAlchemy), con el conector PyMySQL
- **Frontend:** plantillas HTML (Jinja2), CSS, Font Awesome y Chart.js (para el gráfico de ventas)

## Requisitos

- Python 3.11 o superior
- MySQL (servidor en funcionamiento)

## Instalación y ejecución

### 1. Clonar el repositorio

```sh
git clone <url_del_repositorio>
cd <nombre_del_proyecto>
```

### 2. Crear y activar un entorno virtual

En Linux / macOS:

```sh
python3 -m venv venv
source venv/bin/activate
```

En Windows:

```sh
python -m venv venv
venv\Scripts\activate
```

### 3. Instalar las dependencias

```sh
pip install -r requirements.txt
```

El archivo `requirements.txt` tiene las versiones exactas con las que se probó el proyecto. Los paquetes principales son:

- `Flask`: el framework web
- `Flask-SQLAlchemy`: el ORM para trabajar con la base de datos
- `PyMySQL`: el conector entre SQLAlchemy y MySQL
- `python-dotenv`: lee las variables del archivo `.env`
- `cryptography`: PyMySQL la necesita para conectarse a MySQL 8

### 4. Crear la base de datos

La aplicación crea las tablas sola al arrancar, pero la base de datos tiene que existir antes. En MySQL:

```sql
CREATE DATABASE <nombre_de_la_base_de_datos>;
```

### 5. Configurar las variables de entorno

Copia el archivo `.env_example` con el nombre `.env` y completa los datos de tu MySQL:

```sh
MYSQL_USER=<tu_usuario>
MYSQL_PASSWORD=<tu_contraseña>
MYSQL_HOST=<host_de_mysql>
MYSQL_PORT=<puerto_de_mysql>
MYSQL_DB=<nombre_de_la_base_de_datos>
```

> **Nota:** por ahora la aplicación no usa `MYSQL_PORT` y siempre se conecta al puerto por defecto de MySQL (3306).

### 6. Ejecutar la aplicación

```sh
python app.py
```

La aplicación queda disponible en http://127.0.0.1:5000

## Primeros pasos

### Crear el primer administrador

Para crear empleados desde la web hay que ser administrador, así que el primero se carga a mano en la base de datos.

1. Arranca la aplicación al menos una vez, para que se creen las tablas.
2. Con el entorno virtual activado, genera el hash de la contraseña que vas a usar:

   ```sh
   python -c "from werkzeug.security import generate_password_hash; print(generate_password_hash('tu_contraseña'))"
   ```

3. Inserta el administrador en MySQL, pegando el hash del paso anterior:

   ```sql
   INSERT INTO employee (name, surname, email, password, role)
   VALUES ('Nombre', 'Apellido', 'admin@correo.com', '<hash_generado>', 'Administrador');
   ```

   El rol tiene que ser exactamente `Administrador`.

4. Inicia sesión con ese email y la contraseña que usaste en el paso 2. Desde el panel ya puedes crear los demás empleados.

### Cargar datos de ventas

No hay una pantalla para cargar ventas, así que el gráfico aparece vacío hasta que se insertan datos en la tabla `sell`. Por ejemplo:

```sql
INSERT INTO sell (mes, monto) VALUES
  ('Enero', 150000),
  ('Febrero', 180000),
  ('Marzo', 165000);
```

### Cuentas de cliente

Los clientes se registran solos desde la página de login, con el enlace "Regístrate aquí".

## Estructura del proyecto

```
app.py              Punto de entrada: crea la app, registra los blueprints y las tablas
config/config.py    Lee el .env y arma la cadena de conexión a MySQL
models/             Modelos de SQLAlchemy (User, Employee, Supply, Sell, Reserve)
routes/             Rutas (blueprints): auth, users, employees, supplies, sells
utils/decorators.py Decoradores login_required, admin_required y user_required
templates/          Plantillas HTML (Jinja2)
static/             CSS e imágenes
```
