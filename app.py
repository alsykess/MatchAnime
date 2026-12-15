
import streamlit as st
from recommendation import recommend_animes

# Page configuration
st.set_page_config(
    page_title="MatchAnime",
    page_icon="🎌",
    layout="wide"
)

# Language selection
language = st.sidebar.radio(
    "Idioma / Language",
    ["Português", "English"]
)

pt = language == "Português"


def translate(portuguese, english):
    return portuguese if pt else english


def select_option(question, options, key):

    selected = st.selectbox(
        question,
        options,
        format_func=lambda option: (
            option[1] if pt else option[2]
        ),
        key=key
    )

    return selected[0]


# Header
st.title("🎌 MatchAnime")

st.subheader(translate(
    "Descubra seu próximo anime favorito.",
    "Discover your next favorite anime."
))

st.write(translate(
    "1.000 animes. Cinco perguntas. Recomendações personalizadas.",
    "1,000 anime. Five questions. Personalized recommendations."
))

st.divider()

# Quiz
with st.form("anime_quiz"):

    # Question 1
    story = select_option(
        translate(
            "1. Que tipo de história você quer assistir?",
            "1. What kind of story would you like to watch?"
        ),
        [
            ("any", "Qualquer história", "Any story"),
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
            ("Viagem no tempo", "Viagem no tempo", "Time travel")
        ],
        key="story"
    )

    # Question 2
    duration = select_option(
        translate(
            "2. Qual tamanho de anime você prefere?",
            "2. How long should the anime be?"
        ),
        [
            ("any", "Não importa", "Any length"),
            ("short", "Curto — até 13 episódios", "Short — up to 13 episodes"),
            ("medium", "Médio — 14 a 26 episódios", "Medium — 14 to 26 episodes"),
            ("long", "Longo — 27 ou mais episódios", "Long — 27 or more episodes")
        ],
        key="duration"
    )

    # Question 3
    excluded_genre = select_option(
        translate(
            "3. Qual gênero você não quer assistir?",
            "3. Which genre would you like to avoid?"
        ),
        [
            ("any", "Nenhum", "None"),
            ("Action", "Ação", "Action"),
            ("Romance", "Romance", "Romance"),
            ("Comedy", "Comédia", "Comedy"),
            ("Drama", "Drama", "Drama"),
            ("Horror", "Terror", "Horror"),
            ("Fantasy", "Fantasia", "Fantasy"),
            ("Sports", "Esportes", "Sports"),
            ("Supernatural", "Sobrenatural", "Supernatural"),
            ("Mystery", "Mistério", "Mystery")
        ],
        key="excluded_genre"
    )

    # Question 4
    popularity = select_option(
        translate(
            "4. Você prefere um anime popular ou pouco conhecido?",
            "4. Do you prefer popular or lesser-known anime?"
        ),
        [
            ("any", "Indiferente", "Does not matter"),
            ("popular", "Popular", "Popular"),
            ("less_popular", "Pouco conhecido", "Lesser-known")
        ],
        key="popularity"
    )

    # Question 5
    element = select_option(
        translate(
            "5. O que você gostaria de encontrar no anime?",
            "5. What would you like to find in the anime?"
        ),
        [
            ("any", "Qualquer elemento", "Any element"),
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
            ("Virtual Reality", "Realidade virtual", "Virtual reality")
        ],
        key="element"
    )

    submitted = st.form_submit_button(
        translate(
            "Encontrar meu anime",
            "Find my anime"
        ),
        type="primary",
        use_container_width=True
    )

# Generate recommendations
if submitted:

    with st.spinner(translate(
        "Analisando suas preferências...",
        "Analyzing your preferences..."
    )):

        results = recommend_animes(
            story=story,
            duration=duration,
            excluded_genre=excluded_genre,
            popularity=popularity,
            element=element,
            limit=5
        )

    st.session_state["results"] = [
        anime for anime in results
        if anime["compatibility"] is None
        or anime["compatibility"] > 0
    ]


# Display recommendations
if "results" in st.session_state:

    results = st.session_state["results"]

    st.divider()

    st.header(translate(
        "Suas recomendações",
        "Your recommendations"
    ))

    if not results:

        st.warning(translate(
            "Nenhum anime compatível encontrado.",
            "No compatible anime found."
        ))

    for position, anime in enumerate(results, start=1):

        with st.container(border=True):

            image_column, info_column = st.columns([1, 3])

            with image_column:

                if anime["image"]:

                    st.image(
                        anime["image"],
                        width=180
                    )

            with info_column:

                st.subheader(
                    f"{position}. {anime['title']}"
                )

                compatibility = anime["compatibility"]

                if compatibility is not None:

                    st.metric(
                        translate(
                            "Compatibilidade",
                            "Compatibility"
                        ),
                        f"{compatibility:.0f}%"
                    )

                    st.progress(
                        compatibility / 100
                    )

                episodes = anime["episodes"] or translate(
                    "Não informado",
                    "Unknown"
                )

                st.write(
                    translate("Episódios:", "Episodes:"),
                    episodes
                )

                st.write(
                    translate("Gêneros:", "Genres:"),
                    ", ".join(anime["genres"])
                )

    if st.button(translate(
        "Limpar recomendações",
        "Clear recommendations"
    )):

        del st.session_state["results"]

        st.rerun()


# Footer
st.divider()

st.caption(
    "MatchAnime | Python • SQLite • Kitsu API • Streamlit"
    st.markdown("Acesse o [GitHub](https://github.com/alsykess)")
)
st.markdown("Acesse o [GitHub](https://github.com/alsykess)")
