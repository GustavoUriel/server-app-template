# Flask App Template

Template Flask vacío con autenticación Google, conexión MySQL/MariaDB y Docker en el servidor.
Basado en la infraestructura de [vaad-rivit](../vaad-rivit), sin lógica de negocio.

## Arquitectura (dos entornos)

```
WINDOWS (desarrollo)                    SERVIDOR (producción)
─────────────────────                   ─────────────────────
MySQL Server (local)                    Docker: solo contenedor web
Flask con run-local.bat                 MariaDB compartida (red flask_shared_apps)
Sin Docker                              nginx + BEHIND_PROXY=true
```

| | Windows | Servidor |
|---|---------|----------|
| App Flask | `run-local.bat` | `docker compose up` |
| Base de datos | MySQL Server en `127.0.0.1` | MariaDB compartida (`DB_HOST=mariadb`) |
| Docker | No | Solo para la app web |
| Archivos runtime | `instance/` en el proyecto | volumen Docker → `/app/instance` |
| `.env` `DB_HOST` | `mariadb` (no cambiar) | `mariadb` |
| DB efectiva al correr | `127.0.0.1` vía `run-local.bat` | `mariadb` en la red Docker |

## Qué incluye

| Módulo | Descripción |
|--------|-------------|
| `config.py` | Variables de entorno (DB, OAuth, INSTANCE_DIR, BEHIND_PROXY) |
| `extensions.py` | Engine SQLAlchemy, Flask-Login, Authlib OAuth |
| `db/` | Bootstrap de schema + allowlist `app_users` |
| `auth/` | User, decorador `@admin_required` |
| `routes/` | `/`, `/health`, OAuth, `/dashboard`, `/admin_users` |
| `nginx/` | Ejemplo de config para reverse proxy |
| Docker | `Dockerfile`, `docker-compose.yml` (solo web; MariaDB externa) |
| Scripts | `setup-venv.bat`, `new-app.ps1`, `run-local.bat`, `connect-db.bat`, `inspect-instance.sh`, `deploy.*` |
| Tests | `tests/` + CI en `.github/workflows/ci.yml` |

## Setup inicial (Windows)

```powershell
cd C:\code\flaskapp-template
.\setup-venv.bat
```

Editá `.env` con `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `SECRET_KEY`, OAuth Google, etc.
Dejá `DB_HOST=mariadb` (valor para el servidor).

### 1. Crear la base en MySQL Server

Adaptá y ejecutá `initdb/local-windows-setup.sql.example` en MySQL Workbench o:

```powershell
mysql -u root -p < initdb\local-windows-setup.sql.example
```

### 2. Correr la app

```powershell
.\run-local.bat
```

Abrí http://localhost:8000. `run-local.bat` usa `DB_HOST=127.0.0.1` solo en esa sesión.

### 3. Conectar a la base local

```powershell
.\connect-db.bat
```

## DB_HOST en `.env`

**No cambies `DB_HOST` a `127.0.0.1` en `.env`.** Ese archivo debe servir para el deploy en el servidor (`mariadb`).

En Windows, `run-local.bat` y `connect-db.bat` fuerzan `127.0.0.1` automáticamente.

## Archivos en runtime (`instance/`)

JSON, imágenes y uploads van en **`instance/`**. El código usa siempre el mismo path lógico:

```python
from storage import instance_path

avatar = instance_path("avatars", f"{user_id}.jpg")
avatar.write_bytes(data)
```

| Entorno | Dónde quedan físicamente |
|---------|--------------------------|
| **Windows** | `C:\code\tu-app\instance\` (carpeta del proyecto) |
| **Servidor** | Volumen Docker `my_flask_app_instance` montado en `/app/instance` |

`.env`: `INSTANCE_DIR=instance` (no cambiar entre entornos).

- Los archivos **no van al git** (`.gitignore`: `instance/*`).
- En el servidor el volumen **sobrevive** a `docker compose up --build`.
- Se borra solo con `docker compose down -v` (flag `-v`).

### Ver `instance/` en el servidor

```bash
./inspect-instance.sh
# o, con el contenedor corriendo:
docker exec -it my_flask_app_web ls -la /app/instance
```

### Bajar archivos a Windows

```bash
# En el servidor
docker cp my_flask_app_web:/app/instance ./instance-backup
```

```powershell
# En Windows
scp -r usuario@servidor:~/Projects/tu-app/instance-backup C:\Users\PC\Downloads\
```

## Deploy en servidor

```bash
cp .env.example .env   # editar en el servidor
# DB_HOST=mariadb
# BEHIND_PROXY=true
docker network create flask_shared_apps   # solo la primera vez
docker compose up -d --build
```

La MariaDB compartida vive **fuera** de este `docker-compose.yml` (otro contenedor en la red `flask_shared_apps`).

Creá la base en MariaDB del servidor con `initdb/01-create-user.sql.example`.

Copiar y adaptar `nginx/my-flask-app.conf.example`.

Logs: `docker compose logs -f web`

## Autenticación

- Login con Google OAuth.
- Solo emails en `app_users` pueden entrar.
- Primer arranque: `DEFAULT_ADMIN_EMAIL` (`glevcovich@gmail.com`) se inserta como admin si la tabla está vacía.
- Panel admin: **`/admin_users`** (solo administradores).

## ProxyFix y OAuth detrás de nginx

En el servidor: `BEHIND_PROXY=true`. Ver `nginx/my-flask-app.conf.example`.

## Google Cloud Console

URIs de redireccionamiento:
- `http://localhost:8000/auth/callback` (Windows dev)
- `https://tu-dominio.com/auth/callback` (prod)

## Tests

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
pytest
```

---

## Crear una app nueva

```powershell
.\new-app.ps1 -Destination C:\code\mi-nueva-app -AppName "Mi Nueva App" -DbName mi_nueva_app
cd C:\code\mi-nueva-app
.\setup-venv.bat
# Crear DB en MySQL Server (local-windows-setup.sql.example)
# Editar .env
git init
```

---

## Checklist: nueva app

### Windows (desarrollo)

- [ ] Copiar template / `new-app.ps1`
- [ ] `setup-venv.bat`
- [ ] Crear DB y usuario en **MySQL Server** (`initdb/local-windows-setup.sql.example`)
- [ ] Completar `.env` (dejar `DB_HOST=mariadb`, `BEHIND_PROXY=false`)
- [ ] OAuth: URI `http://localhost:8000/auth/callback`
- [ ] `run-local.bat` → probar login y `/admin_users`

### Servidor (producción)

- [ ] Mismo `.env` con `DB_HOST=mariadb`, `BEHIND_PROXY=true`
- [ ] Crear DB/usuario en **MariaDB compartida** (`initdb/01-create-user.sql.example`)
- [ ] `docker compose up -d --build`
- [ ] nginx + SSL
- [ ] OAuth: URI con dominio de producción

---

## Operación (servidor)

| Acción | Comando |
|--------|---------|
| Logs | `docker compose logs -f web` |
| Restart web | `docker compose restart web` |
| Stop | `docker compose down` |
| Ver instance | `./inspect-instance.sh` |
| Deploy | `./deploy.sh` o `deploy.bat` |
