# CommuSafe Backend - Primer Avance Funcional

Backend inicial de CommuSafe construido con Django, Django REST Framework y JWT.

## Alcance de este avance

- Usuario personalizado con roles.
- Registro e inicio de sesion con JWT.
- Perfil autenticado.
- Ejemplo de restriccion por rol para administradores.
- Arquitectura modular preparada para el modulo de incidentes.

## Instalacion

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Pruebas

```bash
python manage.py test
```

## Endpoints base

- `GET /api/status/`
- `POST /api/auth/register/`
- `POST /api/auth/login/`
- `POST /api/auth/refresh/`
- `GET /api/auth/profile/`
- `GET /api/admin-only-test/`

## Flujo de autenticacion actual

- Login: `email` + `password`.
- Registro publico: `first_name`, `last_name`, `email`, `phone`, `apartment`, `password`.
- Todo registro publico se crea con rol `resident`.
- Usuarios `admin` y `security` se gestionan por panel Django/admin en este avance.

## Frontend de validacion (Bootstrap 5)

- URL principal: `GET /`
- URL alterna: `GET /frontend/`
- Permite probar de forma visual:
  - registro de usuario,
  - inicio de sesion,
  - perfil autenticado,
  - endpoint solo administradores,
  - estado del modulo de incidentes.

## Frontend para Live Server

- Archivo: `frontend/index.html`
- Flujo recomendado:
  1. Ejecutar backend Django en `http://127.0.0.1:8000`.
  2. Abrir `frontend/index.html` con la extension Live Server.
  3. Confirmar que Live Server abra en `http://127.0.0.1:5500`.
  4. Usar la interfaz para probar registro, login, profile, admin-only y refresh.
