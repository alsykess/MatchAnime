import sqlite3
import json
import time
from urllib.request import Request, urlopen
from urllib.parse import urlencode
from urllib.error import HTTPError, URLError
from pathlib import Path

BASE_URL = "https://kitsu.io/api/edge/anime"

TOTAL_PAGINAS = 50
ANIMES_POR_PAGINA = 20

caminho = Path(__file__).parent / "animes.db"

conexao = sqlite3.connect(caminho)
cursor = conexao.cursor()

cursor.execute("PRAGMA foreign_keys = ON")


def cadastrar_classificacao(anime_id, nome, tabela, relacao, coluna):

    cursor.execute(
        f"INSERT OR IGNORE INTO {tabela} (nome) VALUES (?)",
        (nome,)
    )

    cursor.execute(
        f"SELECT id FROM {tabela} WHERE nome = ?",
        (nome,)
    )

    item_id = cursor.fetchone()[0]

    cursor.execute(f"""
        INSERT OR IGNORE INTO {relacao}
        (anime_id, {coluna})
        VALUES (?, ?)
    """, (anime_id, item_id))


total = 0

try:

    for pagina in range(TOTAL_PAGINAS):

        parametros = urlencode({
            "page[limit]": ANIMES_POR_PAGINA,
            "page[offset]": pagina * ANIMES_POR_PAGINA,
            "filter[ageRating]": "G,PG",
            "sort": "popularityRank",
            "include": "genres,categories"
        })

        url = f"{BASE_URL}?{parametros}"

        requisicao = Request(
            url,
            headers={
                "Accept": "application/vnd.api+json",
                "User-Agent": "MatchAnime/1.0"
            }
        )

        print(
            f"\nConsultando página {pagina + 1}/{TOTAL_PAGINAS}...",
            flush=True
        )

        with urlopen(requisicao, timeout=30) as resposta:
            dados = json.load(resposta)

        relacionados = {
            (item["type"], item["id"]): item["attributes"]
            for item in dados.get("included", [])
        }

        for anime in dados["data"]:

            atributos = anime["attributes"]

            if atributos.get("ageRating") not in ("G", "PG"):
                continue

            if atributos.get("nsfw"):
                continue

            titulo = atributos["canonicalTitle"]

            cursor.execute(
                "SELECT id FROM animes WHERE titulo = ?",
                (titulo,)
            )

            registro = cursor.fetchone()

            valores = (
                atributos.get("episodeCount"),
                atributos.get("popularityRank"),
                atributos.get("synopsis"),
                (atributos.get("posterImage") or {}).get("original")
            )

            if registro:

                anime_id = registro[0]

                cursor.execute("""
                    UPDATE animes
                    SET episodios = ?,
                        popularidade = ?,
                        sinopse = ?,
                        imagem_url = ?
                    WHERE id = ?
                """, (*valores, anime_id))

            else:

                cursor.execute("""
                    INSERT INTO animes (
                        titulo, episodios, popularidade,
                        sinopse, imagem_url
                    )
                    VALUES (?, ?, ?, ?, ?)
                """, (titulo, *valores))

                anime_id = cursor.lastrowid

            relacoes = anime.get("relationships", {})

            # Importar gêneros
            for item in relacoes.get("genres", {}).get("data") or []:

                atributos_item = relacionados.get(
                    (item["type"], item["id"]), {}
                )

                nome = atributos_item.get("name")

                if nome:
                    cadastrar_classificacao(
                        anime_id,
                        nome,
                        "generos",
                        "anime_generos",
                        "genero_id"
                    )

            # Importar categorias
            for item in relacoes.get("categories", {}).get("data") or []:

                atributos_item = relacionados.get(
                    (item["type"], item["id"]), {}
                )

                nome = atributos_item.get("title")

                if nome:
                    cadastrar_classificacao(
                        anime_id,
                        nome,
                        "elementos",
                        "anime_elementos",
                        "elemento_id"
                    )

            total += 1

            print(f"Importado: {titulo}")

        # Salvar os dados de cada página
        conexao.commit()

        print(f"Total processado: {total}")

        # Verificar se existe outra página
        if not dados.get("links", {}).get("next"):
            break

        time.sleep(2)

except HTTPError as erro:

    print(f"\nErro HTTP: {erro.code}")
    print(erro.read().decode("utf-8", errors="replace"))

except URLError as erro:

    print(f"\nErro de conexão: {erro}")

except KeyboardInterrupt:

    print("\nImportação interrompida pelo usuário.")

finally:

    conexao.rollback()

    cursor.execute("SELECT COUNT(*) FROM animes")
    total_banco = cursor.fetchone()[0]

    conexao.close()

    print(f"\nAnimes processados: {total}")
    print(f"Total de animes no banco: {total_banco}")
