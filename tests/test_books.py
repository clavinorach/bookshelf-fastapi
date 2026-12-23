import pytest
from fastapi.testclient import TestClient

from app.main import app


BOOK = {
    "judul": "A Fictional Book",
    "penulis": "Sample Author",
    "penerbit": "Sample Press",
    "tahun_terbit": 2025,
    "konten": "Example chapter.",
    "iktisar": "A made-up catalogue entry.",
}


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("BOOKSHELF_DB_BACKEND", "sqlite")
    monkeypatch.setenv("BOOKSHELF_SQLITE_PATH", str(tmp_path / "test.sqlite"))
    with TestClient(app) as test_client:
        yield test_client


def create_book(client, **overrides):
    response = client.post("/buku/", json={**BOOK, **overrides})
    assert response.status_code == 201
    return response.json()


def test_crud_lifecycle(client):
    assert client.get("/buku/").json() == []
    created = create_book(client)
    book_id = created["id"]
    assert {k: created[k] for k in BOOK} == BOOK
    assert client.get(f"/buku/{book_id}").json() == created
    assert client.get("/buku/").json() == [created]

    changed = {**BOOK, "judul": "A Revised Book", "tahun_terbit": 2026}
    response = client.put(f"/buku/{book_id}", json=changed)
    assert response.status_code == 200
    assert response.json() == {"id": book_id, **changed}
    # Repeating the same update must still succeed.
    assert client.put(f"/buku/{book_id}", json=changed).status_code == 200
    assert client.get(f"/buku/{book_id}").json() == {"id": book_id, **changed}

    assert client.delete(f"/buku/{book_id}").status_code == 200
    assert client.get("/buku/").json() == []


@pytest.mark.parametrize("method", ["GET", "PUT", "DELETE"])
def test_missing_id_returns_404(client, method):
    kwargs = {"json": BOOK} if method == "PUT" else {}
    response = client.request(method, "/buku/123456", **kwargs)
    assert response.status_code == 404


@pytest.mark.parametrize("overrides", [
    {"judul": ""},
    {"judul": "   "},
    {"penulis": ""},
    {"judul": "x" * 256},
    {"tahun_terbit": -1},
    {"tahun_terbit": 10_000},
    {"tahun_terbit": "unknown"},
    {"konten": ""},
])
def test_invalid_body_rejected(client, overrides):
    response = client.post("/buku/", json={**BOOK, **overrides})
    assert response.status_code == 422
    assert client.get("/buku/").json() == []


def test_required_fields(client):
    assert client.post("/buku/", json={"judul": "Only title"}).status_code == 422
    assert client.get("/buku/abc").status_code == 422
    assert client.get("/buku/0").status_code == 422


def test_nullable_optional_fields_and_parameterized_strings(client):
    special = "Test'; DROP TABLE buku; --"
    created = create_book(client, judul=special, penerbit=None, tahun_terbit=None)
    assert created["judul"] == special
    assert created["penerbit"] is None
    assert created["tahun_terbit"] is None
    assert client.get("/buku/").json() == [created]


def test_data_survives_app_restart(tmp_path, monkeypatch):
    monkeypatch.setenv("BOOKSHELF_DB_BACKEND", "sqlite")
    monkeypatch.setenv("BOOKSHELF_SQLITE_PATH", str(tmp_path / "persist.sqlite"))
    with TestClient(app) as first:
        created = create_book(first)
    with TestClient(app) as second:
        assert second.get(f"/buku/{created['id']}").json() == created


def test_openapi(client):
    response = client.get("/openapi.json")
    assert response.status_code == 200
    assert "/buku/" in response.json()["paths"]
    assert client.get("/docs").status_code == 200
