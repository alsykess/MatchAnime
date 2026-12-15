import sqlite3
from pathlib import Path

# Localização do banco de dados
caminho = Path(__file__).parent / "animes.db"

# Conexão com o banco de dados
conexao = sqlite3.connect(caminho)
cursor = conexao.cursor()

# Ativar chaves estrangeiras
cursor.execute("PRAGMA foreign_keys = ON")

# Criar tabelas
cursor.executescript("""
    CREATE TABLE IF NOT EXISTS animes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT NOT NULL,
        episodios INTEGER,
        popularidade INTEGER,
        sinopse TEXT,
        imagem_url TEXT
    );

    CREATE TABLE IF NOT EXISTS generos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL UNIQUE
    );

    CREATE TABLE IF NOT EXISTS elementos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL UNIQUE
    );

    CREATE TABLE IF NOT EXISTS historias (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL UNIQUE
    );

    CREATE TABLE IF NOT EXISTS anime_generos (
        anime_id INTEGER,
        genero_id INTEGER,
        PRIMARY KEY (anime_id, genero_id),
        FOREIGN KEY (anime_id) REFERENCES animes(id),
        FOREIGN KEY (genero_id) REFERENCES generos(id)
    );

    CREATE TABLE IF NOT EXISTS anime_elementos (
        anime_id INTEGER,
        elemento_id INTEGER,
        PRIMARY KEY (anime_id, elemento_id),
        FOREIGN KEY (anime_id) REFERENCES animes(id),
        FOREIGN KEY (elemento_id) REFERENCES elementos(id)
    );

    CREATE TABLE IF NOT EXISTS anime_historias (
        anime_id INTEGER,
        historia_id INTEGER,
        PRIMARY KEY (anime_id, historia_id),
        FOREIGN KEY (anime_id) REFERENCES animes(id),
        FOREIGN KEY (historia_id) REFERENCES historias(id)
    );
""")

# Salvar alterações
conexao.commit()

# Encerrar conexão
conexao.close()

print("Banco de dados MatchAnime criado com sucesso!")