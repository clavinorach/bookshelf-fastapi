"""Queries for the original Indonesian book fields."""

from . import database, schemas

_COLUMNS = "id, judul, penulis, penerbit, tahun_terbit, konten, iktisar"


def _book_values(book: schemas.BukuBase):
    return (book.judul, book.penulis, book.penerbit, book.tahun_terbit, book.konten, book.iktisar)


def _get_by_id(cursor, buku_id: int):
    database.execute(cursor, f"SELECT {_COLUMNS} FROM buku WHERE id = ?", (buku_id,))
    row = cursor.fetchone()
    return dict(row) if row is not None else None


def get_buku():
    with database.transaction() as cursor:
        database.execute(cursor, f"SELECT {_COLUMNS} FROM buku ORDER BY id")
        return [dict(row) for row in cursor.fetchall()]


def get_buku_by_id(buku_id: int):
    with database.transaction() as cursor:
        return _get_by_id(cursor, buku_id)


def create_buku(buku: schemas.BukuCreate):
    with database.transaction() as cursor:
        database.execute(
            cursor,
            """
            INSERT INTO buku (judul, penulis, penerbit, tahun_terbit, konten, iktisar)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            _book_values(buku),
        )
        return _get_by_id(cursor, cursor.lastrowid)


def update_buku(buku_id: int, buku: schemas.BukuUpdate):
    with database.transaction() as cursor:
        database.execute(
            cursor,
            """
            UPDATE buku
            SET judul = ?, penulis = ?, penerbit = ?, tahun_terbit = ?, konten = ?, iktisar = ?
            WHERE id = ?
            """,
            (*_book_values(buku), buku_id),
        )
        # MySQL reports zero changed rows for a valid no-op update.
        return _get_by_id(cursor, buku_id)


def delete_buku(buku_id: int):
    with database.transaction() as cursor:
        database.execute(cursor, "DELETE FROM buku WHERE id = ?", (buku_id,))
        return cursor.rowcount > 0
