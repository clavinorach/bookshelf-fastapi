# Bookshelf API

A book catalog REST API I built with Python, FastAPI, and MySQL. The public edition also supports SQLite so the application can be tried without installing a database server. It retains the original Indonesian field names and CRUD routes.

## Run locally

Requires Python 3.10 or newer.

```sh
python -m venv .venv
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

Open Swagger UI at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs). The server creates an empty SQLite database in the working directory. Set the optional BOOKSHELF_SQLITE_PATH environment variable to use another local database file.

## Endpoints

| Method | Path | Result |
| --- | --- | --- |
| GET | `/buku/` | List books |
| POST | `/buku/` | Create a book (201) |
| GET | `/buku/{id}` | Get a book |
| PUT | `/buku/{id}` | Replace a book |
| DELETE | `/buku/{id}` | Delete a book |

A missing ID returns 404; invalid input returns 422.

Example POST or PUT body (fictional data):

```json
{
  "judul": "A Fictional Book",
  "penulis": "Sample Author",
  "penerbit": "Sample Press",
  "tahun_terbit": 2025,
  "konten": "Example chapter.",
  "iktisar": "A made-up catalogue entry."
}
```

## Optional MySQL or MariaDB

Install requirements-mysql.txt, create an empty database, and import sql/mysql_schema.sql. Set the following environment variables before starting Uvicorn:

| Variable | Value |
| --- | --- |
| BOOKSHELF_DB_BACKEND | mysql |
| BOOKSHELF_MYSQL_HOST | 127.0.0.1 (default) |
| BOOKSHELF_MYSQL_PORT | 3306 (default) |
| BOOKSHELF_MYSQL_DATABASE | perpustakaan (default) |
| BOOKSHELF_MYSQL_USER | Your database user |
| BOOKSHELF_MYSQL_PASSWORD | Your database password |

Use a user with permission to read, insert, update, and delete the book table. Keep your credentials outside the repository. The original local SQL data and connection configuration are intentionally not published.

## Tests

```sh
pip install -r requirements-dev.txt
python -m pytest -q
```

Tests use separate temporary SQLite files and cover the CRUD lifecycle, unchanged updates, missing IDs, input validation, persistence, and the OpenAPI routes. The MySQL configuration is provided for compatibility with the earlier implementation; the automated suite currently covers SQLite only.

This is a local learning project, not an authenticated multi-user service. Do not expose it directly to the internet without authentication and deployment safeguards.
