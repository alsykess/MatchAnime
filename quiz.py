
from recommendation import recommend_animes


def choose_option(question, options, language):

    print(f"\n{question}\n")

    for index, option in enumerate(options, start=1):

        label = option[1] if language == "pt" else option[2]

        print(f"{index}. {label}")

    while True:

        answer = input("\n> ").strip()

        if answer.isdigit():

            number = int(answer)

            if 1 <= number <= len(options):

                return options[number - 1][0]

        print(
            "Opção inválida!"
            if language == "pt"
            else "Invalid option!"
        )


def start_quiz():

    print("\n===== MATCHANIME =====")
    print("1. Português")
    print("2. English")

    language = "en" if input("> ") == "2" else "pt"

    while True:

        # QUESTION 1: STORY

        story = choose_option(
            "Que tipo de história você quer assistir?"
            if language == "pt"
            else "What kind of story would you like to watch?",

            [
                ("Jornada de aventura", "Aventura", "Adventure"),
                ("Investigação", "Investigação", "Investigation"),
                ("Sobrevivência", "Sobrevivência", "Survival"),
                ("Cotidiano", "Cotidiano", "Daily life"),
                ("Relacionamentos", "Relacionamentos", "Relationships"),
                ("Superação e amadurecimento", "Superação", "Personal growth"),
                ("Competição", "Competição", "Competition"),
                ("Mundos mágicos", "Mundos mágicos", "Magical worlds"),
                ("Viagem para outro mundo", "Outro mundo", "Another world"),
                ("Ficção científica", "Ficção científica", "Science fiction"),
                ("Comédia", "Comédia", "Comedy"),
                ("Histórias emocionantes", "Histórias emocionantes", "Emotional stories"),
                ("Amizade", "Amizade", "Friendship"),
                ("Viagem no tempo", "Viagem no tempo", "Time travel"),
                ("any", "Qualquer história", "Any story")
            ],

            language
        )

        # QUESTION 2: DURATION

        duration = choose_option(
            "Qual tamanho de anime você prefere?"
            if language == "pt"
            else "How long should the anime be?",

            [
                ("short", "Curto - até 13 episódios", "Short - up to 13 episodes"),
                ("medium", "Médio - 14 a 26 episódios", "Medium - 14 to 26 episodes"),
                ("long", "Longo - 27 ou mais episódios", "Long - 27 or more episodes"),
                ("any", "Não importa", "Any length")
            ],

            language
        )

        # QUESTION 3: EXCLUDED GENRE

        excluded_genre = choose_option(
            "Qual gênero você não quer assistir?"
            if language == "pt"
            else "Which genre would you like to avoid?",

            [
                ("Action", "Ação", "Action"),
                ("Romance", "Romance", "Romance"),
                ("Comedy", "Comédia", "Comedy"),
                ("Drama", "Drama", "Drama"),
                ("Horror", "Terror", "Horror"),
                ("Fantasy", "Fantasia", "Fantasy"),
                ("Sports", "Esportes", "Sports"),
                ("Supernatural", "Sobrenatural", "Supernatural"),
                ("Mystery", "Mistério", "Mystery"),
                ("any", "Nenhum", "None")
            ],

            language
        )

        # QUESTION 4: POPULARITY

        popularity = choose_option(
            "Você prefere um anime popular ou pouco conhecido?"
            if language == "pt"
            else "Do you prefer popular or lesser-known anime?",

            [
                ("popular", "Popular", "Popular"),
                ("less_popular", "Pouco conhecido", "Lesser-known"),
                ("any", "Indiferente", "Does not matter")
            ],

            language
        )

        # QUESTION 5: ELEMENTS

        element = choose_option(
            "O que você gostaria de encontrar no anime?"
            if language == "pt"
            else "What would you like to find in the anime?",

            [
                ("Magic", "Magia", "Magic"),
                ("Dragon", "Dragões", "Dragons"),
                ("Elf", "Elfos", "Elves"),
                ("Ninja", "Ninjas", "Ninjas"),
                ("Samurai", "Samurais", "Samurai"),
                ("Pirate", "Piratas", "Pirates"),
                ("Robot", "Robôs", "Robots"),
                ("Alien", "Alienígenas", "Aliens"),
                ("Ghost", "Fantasmas", "Ghosts"),
                ("Detective", "Detetives", "Detectives"),
                ("Superhero", "Super-heróis", "Superheroes"),
                ("School Life", "Vida escolar", "School life"),
                ("Music", "Música", "Music"),
                ("Sports", "Esportes", "Sports"),
                ("Mermaid", "Sereias", "Mermaids"),
                ("Space Travel", "Viagens espaciais", "Space travel"),
                ("Virtual Reality", "Realidade virtual", "Virtual reality"),
                ("any", "Qualquer elemento", "Any element")
            ],

            language
        )

        # GENERATE RECOMMENDATIONS

        results = recommend_animes(
            story=story,
            duration=duration,
            excluded_genre=excluded_genre,
            popularity=popularity,
            element=element,
            limit=5
        )

        print("\n" + "=" * 45)

        print(
            "SUAS RECOMENDAÇÕES"
            if language == "pt"
            else "YOUR RECOMMENDATIONS"
        )

        print("=" * 45)

        if not results:

            print(
                "Nenhum anime encontrado."
                if language == "pt"
                else "No anime found."
            )

        for position, anime in enumerate(results, start=1):

            print(f"\n{position}. {anime['title']}")

            episodes_label = (
                "Episódios" if language == "pt" else "Episodes"
            )

            compatibility_label = (
                "Compatibilidade"
                if language == "pt"
                else "Compatibility"
            )

            episodes = anime["episodes"]

            if episodes is None or episodes <= 0:

                episodes = (
                    "Não informado"
                    if language == "pt"
                    else "Unknown"
                )

            compatibility = anime["compatibility"]

            if compatibility is None:

                compatibility = (
                    "Sem preferências específicas"
                    if language == "pt"
                    else "No specific preferences"
                )

            else:

                compatibility = f"{compatibility}%"

            print(f"{episodes_label}: {episodes}")
            print(f"{compatibility_label}: {compatibility}")
            print("-" * 45)

        restart = input(
            "\nDeseja refazer o quiz? (s/n): "
            if language == "pt"
            else "\nTake the quiz again? (y/n): "
        ).strip().lower()

        if restart not in ("s", "y"):

            print(
                "\nObrigado por utilizar o MatchAnime!"
                if language == "pt"
                else "\nThank you for using MatchAnime!"
            )

            break
