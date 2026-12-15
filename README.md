[README.md](https://github.com/user-attachments/files/36362206/README.md)
# Evaluación IV – Programación Backend (TI3041)

Proyecto académico desarrollado con **Django** y **Django REST Framework** para administrar alumnos y asignaturas por semestre mediante una API REST. El proyecto incorpora autenticación mediante tokens y se conecta a una base de datos MariaDB/MySQL.

## Contenido

- [Tecnologías](#tecnologías)
- [Estructura del proyecto](#estructura-del-proyecto)
- [Configuración y ejecución](#configuración-y-ejecución)
- [Autenticación](#autenticación)
- [Endpoints](#endpoints)
- [Evidencias de funcionamiento](#evidencias-de-funcionamiento)
- [Consideraciones de seguridad](#consideraciones-de-seguridad)

## Tecnologías

- Python
- Django 6.1.1
- Django REST Framework
- Token Authentication (`rest_framework.authtoken`)
- MariaDB/MySQL
- Bruno para probar las solicitudes HTTP
- Frontend de evaluación entregado por el docente

## Estructura del proyecto

```text
evaluacion4/
├── alumnos_app/
│   ├── migrations/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── ...
├── login_app/
│   └── views.py
├── evaluacion4/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── pbe_u4_evaluacion4_front/
├── manage.py
└── README.md
```

> La estructura representa las carpetas principales del repositorio. Los archivos auxiliares y las migraciones se omiten para facilitar la lectura.

## Configuración y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/CarlosMora-06/evaluacion4.git
cd evaluacion4
```

### 2. Crear y activar un entorno virtual

En Windows:

```powershell
python -m venv venv
.\venv\Scripts\activate
```

### 3. Instalar dependencias

Instalar Django y Django REST Framework:

```bash
python -m pip install Django djangorestframework
```

El proyecto utiliza el motor MySQL de Django. También se debe instalar un controlador MySQL compatible con el entorno de Python utilizado. La configuración de conexión se encuentra en `evaluacion4/settings.py`.

> El repositorio revisado no contiene `requirements.txt`. Por eso, las dependencias se indican aquí de forma explícita y no mediante `pip install -r requirements.txt`.

### 4. Configurar la base de datos

Crear en MariaDB/MySQL una base de datos llamada:

```sql
CREATE DATABASE evaluacion4_bd;
```

Revisar los parámetros de conexión en `evaluacion4/settings.py`:

- `NAME`: `evaluacion4_bd`
- `USER`: usuario de MySQL configurado localmente
- `PASSWORD`: contraseña local de MySQL
- `HOST`: `localhost`
- `PORT`: `3306`

Ajustar usuario y contraseña según la instalación local. No publicar credenciales reales.

### 5. Aplicar migraciones

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Crear un usuario administrador

```bash
python manage.py createsuperuser
```

Ingresar el nombre de usuario, correo y contraseña solicitados por Django. Este usuario permite autenticarse y obtener un token para consumir los endpoints protegidos.

### 7. Ejecutar el servidor

```bash
python manage.py runserver
```

El backend queda disponible localmente en:

```text
http://127.0.0.1:8000/
```

## Autenticación

La API utiliza `TokenAuthentication`. Para iniciar sesión, enviar una solicitud `POST` a:

```text
/login
```

Cuerpo JSON de ejemplo:

```json
{
  "username": "TU_USUARIO",
  "password": "TU_CONTRASEÑA"
}
```

La respuesta correcta entrega un token, el nombre de usuario y el identificador del usuario. **No compartir ni subir el token real al repositorio.**

Para consumir los endpoints protegidos, agregar este encabezado HTTP:

```http
Authorization: Token TU_TOKEN
```

La configuración global de permisos utiliza `IsAuthenticated`; por eso las operaciones de alumnos y asignaturas requieren autenticación. El inicio de sesión permite acceso sin token.

Para cerrar sesión, enviar `POST` a:

```text
/logout
```

La operación elimina el token de autenticación asociado al usuario.

## Endpoints

Todas las rutas se definen directamente en `evaluacion4/urls.py`. Las rutas de la API no utilizan barra final.

### Autenticación

| Método | Endpoint | Descripción |
|---|---|---|
| POST | `/login` | Autenticar usuario y obtener token. |
| POST | `/logout` | Cerrar sesión y eliminar el token. |

### Alumnos

| Método | Endpoint | Descripción |
|---|---|---|
| POST, PUT | `/alumno/crear` | Crear un alumno. |
| GET | `/alumnos` | Listar alumnos. |
| GET | `/alumnos/{id}` | Consultar un alumno por ID. |
| PATCH | `/alumno/modificar/{id}` | Modificar parcialmente un alumno. |
| DELETE | `/alumno/eliminar/{id}` | Eliminar un alumno. |
| GET | `/alumno/{id}/asignaturas` | Consultar las asignaturas aprobadas de un alumno. |

### Asignaturas por semestre

| Método | Endpoint | Descripción |
|---|---|---|
| POST, PUT | `/asignatura/crear` | Registrar una asignatura para un alumno. |
| GET | `/asignaturas` | Listar asignaturas registradas. |
| GET | `/asignaturas/{id}` | Consultar una asignatura por ID. |
| PATCH | `/asignatura/modificar/{id}` | Modificar parcialmente una asignatura. |
| DELETE | `/asignatura/eliminar/{id}` | Eliminar una asignatura. |

### Regla de asignaturas aprobadas

El endpoint `/alumno/{id}/asignaturas` busca primero al alumno y luego filtra sus asignaturas con `nota_final` igual o superior a `4.0`.

- Si el alumno existe, responde `200 OK` y entrega la lista de asignaturas aprobadas. Si no tiene asignaturas aprobadas, entrega una lista vacía.
- Si el alumno no existe, responde `404 Not Found`.

## Evidencias de funcionamiento

Las siguientes capturas fueron extraídas del documento de evidencias entregado junto con el proyecto. Los valores sensibles de contraseña y token se ocultaron antes de incorporarlas.

### 1. Creación del superusuario

![Creación del superusuario](docs/imagenes/01_creacion_superusuario.png)

### 2. Inicio de sesión y obtención del token en Bruno

![Prueba de login en Bruno](docs/imagenes/02_login_bruno.png)

### 3. Módulo de alumnos

![Módulo de alumnos](docs/imagenes/03_modulo_alumnos.png)

### 4. Módulo de asignaturas

![Módulo de asignaturas](docs/imagenes/04_modulo_asignaturas.png)

### 5. Listado de asignaturas y registro de peticiones

![Listado de asignaturas y peticiones](docs/imagenes/05_asignaturas_y_petitions.png)

### 6. Respuesta de asignaturas aprobadas

![Respuesta del endpoint de asignaturas aprobadas](docs/imagenes/06_respuesta_asignaturas_aprobadas.png)

### 7. Verificador automático

![Verificador automático](docs/imagenes/07_verificador_automatico.png)

### 8. Cierre de sesión

![Respuesta de logout](docs/imagenes/08_respuesta_logout.png)

## Consideraciones de seguridad

- No subir contraseñas, tokens de autenticación ni claves secretas al repositorio.
- Mantener `SECRET_KEY` fuera del código fuente y cargarla desde variables de entorno.
- No utilizar `DEBUG = True` en un entorno de producción.
- Configurar `ALLOWED_HOSTS` para el entorno donde se despliegue la aplicación.
- Utilizar credenciales de base de datos específicas y con permisos limitados.
- Evitar compartir capturas que muestren tokens o contraseñas reales.

---

**Proyecto:** Evaluación IV – Programación Backend  
**Asignatura:** TI3041
