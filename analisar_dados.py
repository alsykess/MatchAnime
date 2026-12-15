import sqlite3
from pathlib import Path

caminho = Path(__file__).parent / "animes.db"

conexao = sqlite3.connect(caminho)
cursor = conexao.cursor()

print("===== MATCHANIME - ANÁLISE DE DADOS =====")

# Contagem dos registros
for tabela in ["animes", "generos", "elementos", "historias"]:

    cursor.execute(f"SELECT COUNT(*) FROM {tabela}")

    total = cursor.fetchone()[0]

    print(f"{tabela.capitalize()}: {total}")

# Listar gêneros
print("\n===== GÊNEROS DISPONÍVEIS =====")

cursor.execute("""
    SELECT g.nome, COUNT(ag.anime_id) AS quantidade
    FROM generos g
    LEFT JOIN anime_generos ag
    ON g.id = ag.genero_id
    GROUP BY g.id, g.nome
    ORDER BY quantidade DESC
""")

for nome, quantidade in cursor.fetchall():
    print(f"{nome}: {quantidade} animes")

# Listar elementos e categorias
print("\n===== ELEMENTOS E CATEGORIAS =====")

cursor.execute("""
    SELECT e.nome, COUNT(ae.anime_id) AS quantidade
    FROM elementos e
    LEFT JOIN anime_elementos ae
    ON e.id = ae.elemento_id
    GROUP BY e.id, e.nome
    ORDER BY quantidade DESC
""")

for nome, quantidade in cursor.fetchall():
    print(f"{nome}: {quantidade} animes")

conexao.close()
