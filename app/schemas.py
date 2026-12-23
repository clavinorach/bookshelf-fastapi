from typing import Annotated

from pydantic import BaseModel, Field, StringConstraints


BookName = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=255)]
BookText = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100_000)]


class BukuBase(BaseModel):
    judul: BookName
    penulis: BookName
    penerbit: BookName | None = None
    tahun_terbit: int | None = Field(default=None, ge=0, le=9999)
    konten: BookText
    iktisar: BookText


class BukuCreate(BukuBase):
    pass


class BukuUpdate(BukuBase):
    pass


class Buku(BukuBase):
    id: int
