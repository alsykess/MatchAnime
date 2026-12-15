
import sqlite3
from pathlib import Path

DATABASE = Path(__file__).parent / "animes.db"


def get_duration(episodes):

    if episodes is None or episodes <= 0:
        return "unknown"

    if episodes <= 13:
        return "short"

    if episodes <= 26:
        return "medium"

    return "long"


def get_popularity(rank):

    if rank is None or rank <= 0:
        return "unknown"

    if rank <= 500:
        return "popular"

    return "less_popular"


def recommend_animes(
    story,
    duration,
    excluded_genre,
    popularity,
    element,
    limit=5
):

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, titulo, episodios,
               popularidade, sinopse, imagem_url
        FROM animes
    """)

    animes = cursor.fetchall()

    recommendations = []

    for anime in animes:

        anime_id = anime[0]

        # Consultar gêneros
        cursor.execute("""
            SELECT g.nome
            FROM generos g
            JOIN anime_generos ag
            ON g.id = ag.genero_id
            WHERE ag.anime_id = ?
        """, (anime_id,))

        genres = {
            row[0] for row in cursor.fetchall()
        }

        # Consultar elementos
        cursor.execute("""
            SELECT e.nome
            FROM elementos e
            JOIN anime_elementos ae
            ON e.id = ae.elemento_id
            WHERE ae.anime_id = ?
        """, (anime_id,))

        elements = {
            row[0] for row in cursor.fetchall()
        }

        # Consultar tipos de história
        cursor.execute("""
            SELECT h.nome
            FROM historias h
            JOIN anime_historias ah
            ON h.id = ah.historia_id
            WHERE ah.anime_id = ?
        """, (anime_id,))

        stories = {
            row[0] for row in cursor.fetchall()
        }

        # Filtro preventivo de conteúdo
        blocked_tags = {
            "Ecchi", "Loli", "Tentacle",
            "Hentai", "Erotica"
        }

        if blocked_tags.intersection(genres | elements):
            continue

        # Eliminar gêneros indesejados
        if excluded_genre and excluded_genre != "any":

            if excluded_genre in genres | elements:
                continue

        score = 0
        max_score = 0

        # Tipo de história
        if story != "any":

            max_score += 30

            if story in stories:
                score += 30

        # Duração
        if duration != "any":

            max_score += 20

            if get_duration(anime[2]) == duration:
                score += 20

        # Popularidade
        if popularity != "any":

            max_score += 20

            if get_popularity(anime[3]) == popularity:
                score += 20

        # Elemento desejado
        if element != "any":

            max_score += 30

            if element in elements | genres:
                score += 30

        # Calcular compatibilidade
        compatibility = (
            round(score / max_score * 100, 2)
            if max_score > 0
            else None
        )

        recommendations.append({
            "title": anime[1],
            "episodes": anime[2],
            "popularity": anime[3],
            "synopsis": anime[4],
            "image": anime[5],
            "genres": sorted(genres),
            "elements": sorted(elements),
            "stories": sorted(stories),
            "compatibility": compatibility
        })

    connection.close()

    # Ordenar por compatibilidade
    recommendations.sort(
        key=lambda anime: (
            -(anime["compatibility"] or 0),
            anime["popularity"]
            if anime["popularity"] is not None
            else float("inf")
        )
    )

    return recommendations[:limit]
