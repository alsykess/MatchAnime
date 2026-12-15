
import sqlite3
from pathlib import Path

caminho = Path(__file__).parent / "animes.db"

conexao = sqlite3.connect(caminho)
cursor = conexao.cursor()

cursor.execute("PRAGMA foreign_keys = ON")

# Regras de classificação das histórias

regras = {
    "Jornada de aventura": [
        "Adventure", "Fantasy World"
    ],

    "Investigação": [
        "Detective", "Mystery"
    ],

    "Sobrevivência": [
        "Post Apocalypse", "Disaster", "Battle Royale"
    ],

    "Cotidiano": [
        "Slice of Life", "Working Life"
    ],

    "Relacionamentos": [
        "Romance", "Unrequited Love"
    ],

    "Superação e amadurecimento": [
        "Coming Of Age"
    ],

    "Competição": [
        "Sports", "Game"
    ],

    "Mundos mágicos": [
        "Magic", "High Fantasy", "Magical Girl"
    ],

    "Viagem para outro mundo": [
        "Isekai", "Parallel Universe"
    ],

    "Ficção científica": [
        "Science Fiction", "Sci-Fi",
        "Future", "Space Travel"
    ],

    "Comédia": [
        "Comedy", "Parody"
    ],

    "Histórias emocionantes": [
        "Drama", "Angst"
    ],

    "Amizade": [
        "Friendship"
    ],

    "Viagem no tempo": [
        "Time Travel"
    ]
}

print("===== CLASSIFICAÇÃO AUTOMÁTICA =====")

for historia, categorias in regras.items():

    # Cadastrar tipo de história

    cursor.execute("""
        INSERT OR IGNORE INTO historias (nome)
        VALUES (?)
    """, (historia,))

    cursor.execute("""
        SELECT id FROM historias WHERE nome = ?
    """, (historia,))

    historia_id = cursor.fetchone()[0]

    # Criar parâmetros para a consulta SQL

    marcadores = ",".join(
        ["?"] * len(categorias)
    )

    # Buscar animes compatíveis

    cursor.execute(f"""
        SELECT ae.anime_id
        FROM anime_elementos ae
        JOIN elementos e
        ON ae.elemento_id = e.id
        WHERE e.nome IN ({marcadores})

        UNION

        SELECT ag.anime_id
        FROM anime_generos ag
        JOIN generos g
        ON ag.genero_id = g.id
        WHERE g.nome IN ({marcadores})
    """, categorias + categorias)

    animes = cursor.fetchall()

    # Relacionar animes aos tipos de história

    for (anime_id,) in animes:

        cursor.execute("""
            INSERT OR IGNORE INTO anime_historias
            (anime_id, historia_id)
            VALUES (?, ?)
        """, (anime_id, historia_id))

    print(f"{historia}: {len(animes)} animes")

conexao.commit()

cursor.execute("""
    SELECT COUNT(DISTINCT anime_id)
    FROM anime_historias
""")

total = cursor.fetchone()[0]

conexao.close()

print(f"\nTotal de animes classificados: {total}")
print("Classificação concluída!")
