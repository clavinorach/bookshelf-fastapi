-- Run inside an empty, user-created database (not an existing local database).
-- Schema only; the original SQL dump records are deliberately excluded.
CREATE TABLE IF NOT EXISTS buku (
    id INT NOT NULL AUTO_INCREMENT,
    judul VARCHAR(255) NOT NULL,
    penulis VARCHAR(255) NOT NULL,
    penerbit VARCHAR(255) DEFAULT NULL,
    tahun_terbit INT DEFAULT NULL,
    konten MEDIUMTEXT NOT NULL,
    iktisar MEDIUMTEXT NOT NULL,
    PRIMARY KEY (id),
    CHECK (tahun_terbit BETWEEN 0 AND 9999)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
