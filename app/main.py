"""CRUD endpoints for a small book catalogue."""

from contextlib import asynccontextmanager
from typing import Annotated

from fastapi import FastAPI, HTTPException, Path, status

from . import crud, database, schemas

BookId = Annotated[int, Path(gt=0)]


@asynccontextmanager
async def lifespan(app: FastAPI):
    database.initialize_database()
    yield


app = FastAPI(
    title="Bookshelf API",
    description="Manage a book catalogue using FastAPI and SQLite or MySQL.",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/buku/", response_model=list[schemas.Buku])
def get_buku():
    return crud.get_buku()


@app.get("/buku/{buku_id}", response_model=schemas.Buku)
def get_buku_by_id(buku_id: BookId):
    buku = crud.get_buku_by_id(buku_id)
    if buku is None:
        raise HTTPException(status_code=404, detail="Buku tidak ditemukan")
    return buku


@app.post("/buku/", response_model=schemas.Buku, status_code=status.HTTP_201_CREATED)
def create_buku(buku: schemas.BukuCreate):
    return crud.create_buku(buku)


@app.put("/buku/{buku_id}", response_model=schemas.Buku)
def update_buku(buku_id: BookId, buku: schemas.BukuUpdate):
    buku_updated = crud.update_buku(buku_id, buku)
    if buku_updated is None:
        raise HTTPException(status_code=404, detail="Buku tidak ditemukan")
    return buku_updated


@app.delete("/buku/{buku_id}", response_model=dict)
def delete_buku(buku_id: BookId):
    if not crud.delete_buku(buku_id):
        raise HTTPException(status_code=404, detail="Buku tidak ditemukan")
    return {"message": "Buku berhasil dihapus"}
