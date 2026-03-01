# Full Stack FastAPI Template — Backend Edition

<a href="https://github.com/fastapi/full-stack-fastapi-template/actions?query=workflow%3A%22Test+Backend%22" target="_blank"><img src="https://github.com/fastapi/full-stack-fastapi-template/workflows/Test%20Backend/badge.svg" alt="Test Backend"></a>
<a href="https://coverage-badge.samuelcolvin.workers.dev/redirect/fastapi/full-stack-fastapi-template" target="_blank"><img src="https://coverage-badge.samuelcolvin.workers.dev/fastapi/full-stack-fastapi-template.svg" alt="Coverage"></a>

A modern, production-ready **FastAPI backend template** with SQLAlchemy 2.0 ORM, PostgreSQL, JWT authentication, and multi-tenant support. Perfect for building scalable SaaS applications and API-driven projects.

## Technology Stack and Features

### Backend

- ⚡ [**FastAPI**](https://fastapi.tiangolo.com) for the Python REST API.
  - 🧰 [SQLAlchemy 2.0](https://www.sqlalchemy.org) for robust ORM and database interactions.
  - 🔍 [Pydantic](https://docs.pydantic.dev) for data validation and API schemas.
  - 💾 [PostgreSQL](https://www.postgresql.org) as the SQL database.
  - 🔑 JWT (JSON Web Token) authentication with role-based access control.
  - 📫 Email-based password recovery with [Mailcatcher](https://mailcatcher.me) for local testing.
  - ✅ Comprehensive tests with [Pytest](https://pytest.org).

### Multi-Tenant Architecture

- 🏢 Support for multiple tenants (organizations) in a single deployment.
- 👥 Flexible role-based access control (RBAC).
- 🔒 Secure password hashing (bcrypt, 12 rounds).
- 🛡️ Tenant-scoped data isolation with configurable scoping strategy.

### Architecture Highlights

- 🐋 [Docker Compose](https://www.docker.com) for local development and production.
- 📞 [Traefik](https://traefik.io) reverse proxy with automatic HTTPS (production).
- 🏭 CI/CD ready via GitHub Actions.
- 🧪 Fully tested and production-ready structure.

### Interactive API Documentation

**Access at:** `http://localhost:8000/docs` (Swagger UI)

**Alternative:** `http://localhost:8000/redoc` (ReDoc)

## Quick Start — Backend Only

### Prerequisites

- **Python 3.9+** (or use `uv` to manage it separately)
- **PostgreSQL 13+** (via Docker recommended)
- **Docker & Docker Compose** (optional, but recommended)

### Local Setup with Docker Compose (Recommended)

```bash
# Clone the repository
git clone <repo-url>
cd full-stack-fastapi-template

# Start all services (PostgreSQL, FastAPI, Adminer, Mailcatcher)
docker compose up -d

# View logs to confirm services are running
docker compose logs -f backend
```

**Services will be available at:**

- FastAPI Backend: `http://localhost:8000`
- API Docs (Swagger): `http://localhost:8000/docs`
- Adminer (Database UI): `http://localhost:8080`
- Mailcatcher (Email Testing): `http://localhost:1080`

### Local Setup with uv (Python only, no Docker)

If you prefer running the backend locally without Docker:

```bash
# Install uv if not already installed
# See: https://docs.astral.sh/uv/

# Create and activate environment
uv sync

# Copy and configure environment variables
cp .env.example .env
# Edit .env with your PostgreSQL credentials

# Run database migrations
uv run alembic upgrade head

# Start the backend server
uv run uvicorn app.main:app --reload
```

**Access:**

- API: `http://localhost:8000`
- Docs: `http://localhost:8000/docs`

---

## How To Use It

You can **just fork or clone** this repository and use it as is.

✨ It just works. ✨

### How to Use a Private Repository

If you want to have a private repository, GitHub won't allow you to simply fork it as it doesn't allow changing the visibility of forks.

But you can do the following:

- Create a new GitHub repo, for example `my-full-stack`.
- Clone this repository manually, set the name with the name of the project you want to use, for example `my-full-stack`:

```bash
git clone git@github.com:fastapi/full-stack-fastapi-template.git my-full-stack
```

- Enter into the new directory:

```bash
cd my-full-stack
```

- Set the new origin to your new repository, copy it from the GitHub interface, for example:

```bash
git remote set-url origin git@github.com:octocat/my-full-stack.git
```

---

## Project Structure

```
backend/
├── app/
│   ├── api/
│   │   ├── deps.py                  # Dependency injection (session, auth, user)
│   │   ├── main.py                  # API router aggregation
│   │   └── routes/
│   │       ├── users.py             # User CRUD endpoints
│   │       └── items.py             # Item CRUD endpoints (template)
│   ├── alembic/
│   │   ├── env.py                   # Migration environment
│   │   └── versions/                # Migration files
│   ├── core/
│   │   ├── config.py                # Environment configuration
│   │   ├── db.py                    # Database engine & session factory
│   │   └── security.py              # Password hashing & JWT auth
│   ├── models.py                    # SQLAlchemy ORM models
│   ├── schemas.py                   # Pydantic request/response schemas
│   ├── crud.py                      # Database operations (Create, Read, Update, Delete)
│   ├── main.py                      # FastAPI app initialization
│   ├── initial_data.py              # Seed initial data (superuser)
│   └── utils.py                     # Helper utilities
├── pyproject.toml                   # Python dependencies (uv)
├── Dockerfile                       # Backend container image
└── tests/
    ├── api/
    ├── crud/
    └── utils/
```

```bash
git push -u origin master
```

### Update From the Original Template

After cloning the repository, and after doing changes, you might want to get the latest changes from this original template.

- Make sure you added the original repository as a remote, you can check it with:

```bash
git remote -v

origin    git@github.com:octocat/my-full-stack.git (fetch)
origin    git@github.com:octocat/my-full-stack.git (push)
upstream    git@github.com:fastapi/full-stack-fastapi-template.git (fetch)
upstream    git@github.com:fastapi/full-stack-fastapi-template.git (push)
```

- Pull the latest changes without merging:

```bash
git pull --no-commit upstream master
```

This will download the latest changes from this template without committing them, that way you can check everything is right before committing.

- If there are conflicts, solve them in your editor.

- Once you are done, commit the changes:

```bash
git merge --continue
```

### Configure

You can then update configs in the `.env` files to customize your configurations.

Before deploying it, make sure you change at least the values for:

- `SECRET_KEY`
- `FIRST_SUPERUSER_PASSWORD`
- `POSTGRES_PASSWORD`

You can (and should) pass these as environment variables from secrets.

Read the [deployment.md](./deployment.md) docs for more details.

### Generate Secret Keys

Some environment variables in the `.env` file have a default value of `changethis`.

You have to change them with a secret key, to generate secret keys you can run the following command:

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Copy the content and use that as password / secret key. And run that again to generate another secure key.

## How To Use It - Alternative With Copier

This repository also supports generating a new project using [Copier](https://copier.readthedocs.io).

It will copy all the files, ask you configuration questions, and update the `.env` files with your answers.

### Install Copier

You can install Copier with:

```bash
# Generate auto migration
uv run alembic revision --autogenerate -m "Description of change"

# Apply migration
uv run alembic upgrade head

# Downgrade (if needed)
uv run alembic downgrade -1
```

---

## Support & Contributions

For contributing, see [CONTRIBUTING.md](./CONTRIBUTING.md).

Report issues on GitHub Issues.

---

## License

MIT License - See [LICENSE](./LICENSE)

````

If you have `pipx` and you didn't install `copier`, you can run it directly:

```bash
pipx run copier copy https://github.com/fastapi/full-stack-fastapi-template my-awesome-project --trust
```

**Note** the `--trust` option is necessary to be able to execute a [post-creation script](https://github.com/fastapi/full-stack-fastapi-template/blob/master/.copier/update_dotenv.py) that updates your `.env` files.

### Input Variables

Copier will ask you for some data, you might want to have at hand before generating the project.

But don't worry, you can just update any of that in the `.env` files afterwards.

The input variables, with their default values (some auto generated) are:

- `project_name`: (default: `"FastAPI Project"`) The name of the project, shown to API users (in .env).
- `stack_name`: (default: `"fastapi-project"`) The name of the stack used for Docker Compose labels and project name (no spaces, no periods) (in .env).
- `secret_key`: (default: `"changethis"`) The secret key for the project, used for security, stored in .env, you can generate one with the method above.
- `first_superuser`: (default: `"admin@example.com"`) The email of the first superuser (in .env).
- `first_superuser_password`: (default: `"changethis"`) The password of the first superuser (in .env).
- `smtp_host`: (default: "") The SMTP server host to send emails, you can set it later in .env.
- `smtp_user`: (default: "") The SMTP server user to send emails, you can set it later in .env.
- `smtp_password`: (default: "") The SMTP server password to send emails, you can set it later in .env.
- `emails_from_email`: (default: `"info@example.com"`) The email account to send emails from, you can set it later in .env.
- `postgres_password`: (default: `"changethis"`) The password for the PostgreSQL database, stored in .env, you can generate one with the method above.
- `sentry_dsn`: (default: "") The DSN for Sentry, if you are using it, you can set it later in .env.

## Backend Development

Backend docs: [backend/README.md](./backend/README.md).

## Frontend Development

Frontend docs: [frontend/README.md](./frontend/README.md).

## Deployment

Deployment docs: [deployment.md](./deployment.md).

## Development

General development docs: [development.md](./development.md).

This includes using Docker Compose, custom local domains, `.env` configurations, etc.

## Release Notes

Check the file [release-notes.md](./release-notes.md).

## License

The Full Stack FastAPI Template is licensed under the terms of the MIT license.
````
