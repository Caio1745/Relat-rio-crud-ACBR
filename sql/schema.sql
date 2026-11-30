
CREATE TABLE IF NOT EXISTS vaga (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,

    titulo   TEXT NOT NULL,

    empresa  TEXT NOT NULL CHECK (length(empresa) >= 3),

    telefone TEXT NOT NULL CHECK (telefone LIKE '19%')
);
