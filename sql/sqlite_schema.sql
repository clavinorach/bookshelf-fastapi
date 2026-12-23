-- Schema only. No records from the original local database are included.
CREATE TABLE IF NOT EXISTS buku (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    judul TEXT NOT NULL CHECK (length(trim(judul)) BETWEEN 1 AND 255),
    penulis TEXT NOT NULL CHECK (length(trim(penulis)) BETWEEN 1 AND 255),
    penerbit TEXT,
    tahun_terbit INTEGER CHECK (tahun_terbit BETWEEN 0 AND 9999),
    konten TEXT NOT NULL,
    iktisar TEXT NOT NULL
);
