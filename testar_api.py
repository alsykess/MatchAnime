import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

url = "https://graphql.anilist.co"

query = """
query {
    Media(idMal: 34798, type: ANIME, isAdult: false) {
        id
        title {
            romaji
            english
        }
        episodes
        popularity
        genres
        tags {
            name
            rank
            isAdult
            isMediaSpoiler
            isGeneralSpoiler
        }
    }
}
"""

dados = json.dumps({"query": query}).encode("utf-8")

requisicao = Request(
    url,
    data=dados,
    headers={
        "Content-Type": "application/json",
        "Accept": "application/json"
    },
    method="POST"
)

try:
    print("Conectando à AniList...", flush=True)

    with urlopen(requisicao, timeout=30) as resposta:
        resultado = json.load(resposta)

    if resultado.get("errors"):
        print(resultado["errors"])
    else:
        anime = resultado["data"]["Media"]

        anime["tags"] = [
            tag for tag in anime["tags"]
            if not tag["isAdult"]
            and not tag["isMediaSpoiler"]
            and not tag["isGeneralSpoiler"]
        ]

        print(json.dumps(
            anime, indent=4, ensure_ascii=False
        ))

        print("\nConexão realizada com sucesso!")

except HTTPError as erro:
    print(f"Erro HTTP: {erro.code}")
    print(erro.read().decode("utf-8"))

except URLError as erro:
    print(f"Erro de conexão: {erro}")
