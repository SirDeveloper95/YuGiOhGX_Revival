import streamlit as st
import requests
from collections import Counter

# ---------------------------------------------------------
# CONFIGURAZIONE BASE
# ---------------------------------------------------------

st.set_page_config(
    page_title="GX Revival – Deck Checker",
    page_icon="🃏",
    layout="wide"
)

# ---------------------------------------------------------
# STILE CUSTOM
# ---------------------------------------------------------

st.markdown(
    """
    <style>
    body {
        background: radial-gradient(circle at top, #1b1f3b 0, #05060b 55%, #020308 100%);
        color: #f5f5f5;
        font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }
    .main > div {
        padding-top: 1rem;
    }
    .block-container {
        padding-top: 1.5rem !important;
    }
    h1, h2, h3 {
        font-weight: 700;
        letter-spacing: 0.03em;
    }
    .title-gx {
        font-size: 2.4rem;
        font-weight: 800;
        text-align: center;
        margin-bottom: 0.2rem;
        background: linear-gradient(90deg, #ffdd73, #ff9bd4, #8bffb0);
        -webkit-background-clip: text;
        color: transparent;
    }
    .subtitle-gx {
        text-align: center;
        font-size: 0.95rem;
        color: #c7c7ff;
        margin-bottom: 1.5rem;
    }
    .gx-card {
        background: rgba(10, 12, 30, 0.9);
        border-radius: 14px;
        padding: 1.1rem 1.2rem;
        border: 1px solid rgba(255, 255, 255, 0.06);
        box-shadow: 0 0 25px rgba(0, 0, 0, 0.55);
    }
    .pill {
        display: inline-flex;
        align-items: center;
        padding: 0.25rem 0.7rem;
        border-radius: 999px;
        font-size: 0.8rem;
        margin-right: 0.35rem;
        margin-bottom: 0.35rem;
        border: 1px solid rgba(255,255,255,0.18);
        background: rgba(255,255,255,0.04);
    }
    .pill-forbidden {
        border-color: #ff6b81;
        color: #ffb3c0;
        background: rgba(255, 107, 129, 0.08);
    }
    .pill-limited {
        border-color: #ffd166;
        color: #ffe29a;
        background: rgba(255, 209, 102, 0.08);
    }
    .pill-semi {
        border-color: #6bcfff;
        color: #bde6ff;
        background: rgba(107, 207, 255, 0.08);
    }
    .pill-mult {
        border-color: #8bffb0;
        color: #c9ffdd;
        background: rgba(139, 255, 176, 0.08);
    }
    .gx-section-title {
        font-size: 1.1rem;
        font-weight: 700;
        margin-bottom: 0.4rem;
    }
    .gx-mono {
        font-family: "JetBrains Mono", "Fira Code", monospace;
        font-size: 0.9rem;
        white-space: pre-wrap;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------------------------------------------------------
# TITOLI
# ---------------------------------------------------------

st.markdown('<div class="title-gx">Yu‑Gi‑Oh! GX Revival – Deck Checker</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle-gx">Analisi deck, banlist dedicata, carte premianti e moltiplicatore personalizzato.</div>', unsafe_allow_html=True)

st.image("header.png", use_column_width=True)

# ---------------------------------------------------------
# 1) CARICAMENTO DATABASE DA API
# ---------------------------------------------------------

@st.cache_data(show_spinner=True)
def load_card_database():
    url = "https://db.ygoprodeck.com/api/v7/cardinfo.php"
    r = requests.get(url)
    r.raise_for_status()
    data = r.json()["data"]
    return {str(card["id"]): card["name"] for card in data}

with st.spinner("Caricamento database carte da YGOPRODeck..."):
    try:
        ID_TO_NAME = load_card_database()
        st.success("Database carte caricato correttamente ✅")
    except Exception as e:
        st.error("Errore nel caricamento del database carte. Controlla la connessione.")
        st.stop()

# ---------------------------------------------------------
# 2) BANLIST
# ---------------------------------------------------------

FORBIDDEN = {
    "chaos emperor dragon - envoy of the end",
    "cyber jar",
    "magical scientist",
    "witch of the black forest",
    "yata-garasu",
    "victory dragon",
    "makyura the destructor",
    "raigeki",
    "harpie's feather duster",
    "mirage of nightmare",
    "dark hole",
    "last will",
    "butterfly dagger - elma",
    "the forceful sentry",
    "painful choice",
    "change of heart",
    "confiscation",
    "imperial order",
    "exchange of the spirit",
}

LIMITED = {
    "left arm of the forbidden one",
    "left leg of the forbidden one",
    "right arm of the forbidden one",
    "right leg of the forbidden one",
    "exodia the forbidden one",
    "black luster soldier - envoy of the beginning",
    "breaker the magical warrior",
    "d.d. warrior lady",
    "dark magician of chaos",
    "exiled force",
    "injection fairy lily",
    "morphing jar",
    "protector of the sanctuary",
    "reflect bounder",
    "sangan",
    "sinister serpent",
    "tribe-infecting virus",
    "marshmallon",
    "dandylion",
    "card trooper",
    "tsukuyomi",
    "elemental hero stratos",
    "destiny hero - disk commander",
    "green baboon, defender of the forest",
    "neo-spacian grand mole",
    "raiza the storm monarch",
    "snipe hunter",
    "spirit reaper",
    "treeborn frog",
    "gorz the emissary of darkness",
    "card destruction",
    "delinquent duo",
    "graceful charity",
    "heavy storm",
    "lightning vortex",
    "mage power",
    "pot of greed",
    "premature burial",
    "snatch steal",
    "swords of revealing light",
    "united we stand",
    "advanced ritual art",
    "brain control",
    "chain strike",
    "dimension fusion",
    "fissure",
    "future fusion",
    "giant trunade",
    "gold sarcophagus",
    "megamorph",
    "monster reborn",
    "mystical space typhoon",
    "smashing ground",
    "ceasefire",
    "call of the haunted",
    "deck devastation virus",
    "magic cylinder",
    "mirror force",
    "reckless greed",
    "ring of destruction",
    "torrential tribute",
    "crush card virus",
    "mind crush",
    "the transmigration prophecy",
    "wall of revealing light",
    "ultimate offering",
    "last turn",
}

SEMI_LIMITED = {
    "cyber dragon",
    "destiny hero - malicious",
    "light and darkness dragon",
    "rescue cat",
    "mask of darkness",
    "necroface",
    "abyss soldier",
    "dark scorpion - chick the yellow",
    "marauding captain",
    "vampire lord",
    "dark armed dragon",
    "judgment dragon",
    "night assailant",
    "phantom of chaos",
    "jinzo",
    "creature swap",
    "emergency provisions",
    "level limit - area b",
    "nobleman of crossout",
    "reinforcement of the army",
    "monster gate",
    "reasoning",
    "limiter removal",
    "overload fusion",
    "upstart goblin",
    "card of safe return",
    "book of moon",
    "foolish burial",
    "magical stone excavation",
    "good goblin housekeeping",
    "return from the different dimension",
    "trap dustshoot",
    "gravity bind",
}

# ---------------------------------------------------------
# 3) CARTE PREMIANTI
# ---------------------------------------------------------

REWARDED = {
    # Tier A – 0.15
    "ebon magician curran": 0.15,
    "nemuriko": 0.15,
    "karate man": 0.15,
    "silver fang": 0.15,
    "red archery girl": 0.15,
    "jigen bakudan": 0.15,
    "two-pronged attack": 0.15,
    "uraby": 0.15,
    "meda bat": 0.15,
    "dissolverock": 0.15,
    "dragon treasure": 0.15,
    "legendary sword": 0.15,
    "sogen": 0.15,
    "forest": 0.15,
    "wasteland": 0.15,
    "destroyer golem": 0.15,
    "ryu-kishin powered": 0.15,
    "saggi the dark clown": 0.15,
    "queen's double": 0.15,
    "ojama yellow": 0.15,
    "ojama black": 0.15,
    "ojama green": 0.15,
    "ojama country": 0.15,
    "volcanic rat": 0.15,
    "volcanic hammerer": 0.15,
    "volcanic blaster": 0.15,
    "gyroid": 0.15,
    "cycroid": 0.15,
    "ancient gear cannon": 0.15,
    "ancient gear explosive": 0.15,
    "cyber kirin": 0.15,
    "cyber tutu": 0.15,
    "cyber etoile": 0.15,
    "feral imp": 0.15,
    "kuriboh": 0.15,
    "castle walls": 0.15,
    "time wizard": 0.15,
    "baby dragon": 0.15,
    "lady of faith": 0.15,
    "mushroom man #2": 0.15,
    "cocoon of evolution": 0.15,
    "blast with chain": 0.15,
    "the dragon dwelling in the cave": 0.15,
    "convulsion of nature": 0.15,
    "ready for intercepting": 0.15,
    "wroughtweiler": 0.15,
    "hero signal": 0.15,
    "a hero emerges": 0.15,
    "reload": 0.15,
    "feather shot": 0.15,
    "bubble shuffle": 0.15,
    "spark blaster": 0.15,
    "burst return": 0.15,
    "amethyst cat": 0.15,
    "cobalt eagle": 0.15,
    "toon mermaid": 0.15,
    "basic insect": 0.15,
    "armed ninja": 0.15,
    "spirit of the harp": 0.15,
    "stone ogre grotto": 0.15,
    "sonic duck": 0.15,
    "kojikocy": 0.15,
    "celtic guardian": 0.15,

    # Tier B – 0.10
    "dragon capture jar": 0.10,
    "ojama king": 0.10,
    "volcanic scattershot": 0.10,
    "arcana force i - the magician": 0.10,
    "arcana force iii - the empress": 0.10,
    "arcana force iv - the emperor": 0.10,
    "arcana force vi - the lovers": 0.10,
    "blazing hiita": 0.10,
    "storming wynn": 0.10,
    "raging eria": 0.10,
    "avalanching aussa": 0.10,
    "ancient gear": 0.10,
    "elemental hero avian": 0.10,
    "elemental hero bubbleman": 0.10,
    "elemental hero burstinatrix": 0.10,
    "destiny hero - captain tenacious": 0.10,
    "destiny hero - blade master": 0.10,
    "destiny hero - departed": 0.10,
    "destiny hero - doom lord": 0.10,
    "polymerization": 0.10,
    "elemental hero sparkman": 0.10,
    "elemental hero wildheart": 0.10,
    "elemental hero clayman": 0.10,
    "neo-spacian aqua dolphin": 0.10,
    "flare scarab": 0.10,
    "air hummingbird": 0.10,
    "crystal beast ruby carbuncle": 0.10,
    "arcana force 0 - the fool": 0.10,
    "toon summoned skull": 0.10,
    "toon gemini elf": 0.10,
    "manga ryu-ran": 0.10,

    # Tier C – 0.05
    "dark magician": 0.05,
    "dark magician girl": 0.05,
    "red-eyes black dragon": 0.05,
    "blue-eyes white dragon": 0.05,
    "summoned skull": 0.05,
    "shining angel": 0.05,
    "sonic bird": 0.05,
    "airknight parshath": 0.05,
    "toll": 0.05,
    "dark factory of mass production": 0.05,
    "senju of the thousand hands": 0.05,
    "manju of the ten thousand hands": 0.05,
    "steamroid": 0.05,
    "thunder nyan nyan": 0.05,
    "destiny hero - defender": 0.05,
    "elemental hero neos": 0.05,
    "elemental hero bladedge": 0.05,
    "destiny hero - dogma": 0.05,
    "destiny hero - dasher": 0.05,
    "destiny hero - dreadmaster": 0.05,
    "destiny hero - double dude": 0.05,
}

# ---------------------------------------------------------
# 4) FUNZIONI DI SUPPORTO
# ---------------------------------------------------------

def normalize(name: str) -> str:
    return name.strip().lower()

def get_limit(norm_name: str) -> int:
    if norm_name in FORBIDDEN:
        return 0
    if norm_name in LIMITED:
        return 1
    if norm_name in SEMI_LIMITED:
        return 2
    return 3

def parse_ydk(text: str):
    main, extra, side = [], [], []
    section = None
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.lower() == "#main":
            section = "main"
            continue
        if line.lower() == "#extra":
            section = "extra"
            continue
        if line.lower().startswith("!side"):
            section = "side"
            continue
        if section == "main":
            main.append(line)
        elif section == "extra":
            extra.append(line)
        elif section == "side":
            side.append(line)
    return main, extra, side

def convert_id_or_name(raw: str) -> str:
    raw = raw.strip()
    if raw.isdigit() and raw in ID_TO_NAME:
        return ID_TO_NAME[raw]
    return raw

# ---------------------------------------------------------
# LAYOUT A SCHEDE
# ---------------------------------------------------------

tab_deck, tab_rules = st.tabs(["🧪 Analisi Deck", "📜 Regolamento"])

# ---------------------------------------------------------
# TAB 1 – ANALISI DECK
# ---------------------------------------------------------

with tab_deck:
    st.markdown('<div class="gx-card">', unsafe_allow_html=True)

    st.markdown('<div class="gx-section-title">Caricamento Deck</div>', unsafe_allow_html=True)
    col1, col2 = st.columns([1.2, 1])

    with col1:
        uploaded = st.file_uploader("Carica un file .ydk da DuelingBook", type=["ydk"])
        player_name = st.text_input("Nome giocatore (opzionale)", value="Giocatore")

    with col2:
        st.info(
            "Formato match: **Bo3** (2 su 3) con siding.\n\n"
            "Vittoria = **3 punti × M**\n"
            "Sconfitta = **0 punti**"
        )

    if uploaded:
        text = uploaded.read().decode("utf-8", errors="ignore")
        main, extra, side = parse_ydk(text)

        st.markdown("---")
        st.markdown('<div class="gx-section-title">Struttura del Deck</div>', unsafe_allow_html=True)
        c1, c2, c3 = st.columns(3)
        c1.metric("Main Deck", len(main))
        c2.metric("Extra Deck", len(extra))
        c3.metric("Side Deck", len(side))

        if len(main) < 40:
            st.error("Il Main Deck contiene meno di 40 carte. Il formato richiede almeno 40 carte.")
        else:
            # Conversione ID → Nome
            main_names = [convert_id_or_name(c) for c in main]
            side_names = [convert_id_or_name(c) for c in side]

            # Conteggi e banlist
            counts = Counter([normalize(c) for c in main_names + side_names])

            violations = []
            forbidden_used = []
            limited_over = []
            semi_over = []

            for norm_name, count in counts.items():
                limit = get_limit(norm_name)
                if limit == 0 and count > 0:
                    forbidden_used.append(norm_name)
                    violations.append(f"PROIBITA: {norm_name} – {count} copie")
                elif limit == 1 and count > 1:
                    limited_over.append(norm_name)
                    violations.append(f"LIMITATA: {norm_name} – {count} copie")
                elif limit == 2 and count > 2:
                    semi_over.append(norm_name)
                    violations.append(f"SEMILIMITATA: {norm_name} – {count} copie")

            # Carte premianti e moltiplicatore
            rewarded_found = []
            Y = 0.0
            seen_rewarded = set()

            for card in main_names:
                norm = normalize(card)
                if norm in REWARDED and norm not in seen_rewarded:
                    val = REWARDED[norm]
                    Y += val
                    seen_rewarded.add(norm)
                    rewarded_found.append((card, val))

            M = 1 + Y

            st.markdown("---")
            st.markdown('<div class="gx-section-title">Esito Analisi</div>', unsafe_allow_html=True)

            pill_container = st.container()
            with pill_container:
                pill_html = '<div>'
                if forbidden_used:
                    pill_html += f'<span class="pill pill-forbidden">Proibite: {len(forbidden_used)}</span>'
                if limited_over:
                    pill_html += f'<span class="pill pill-limited">Limitate (oltre limite): {len(limited_over)}</span>'
                if semi_over:
                    pill_html += f'<span class="pill pill-semi">Semi-limitate (oltre limite): {len(semi_over)}</span>'
                pill_html += f'<span class="pill pill-mult">Moltiplicatore M: {M:.2f}x</span>'
                pill_html += '</div>'
                st.markdown(pill_html, unsafe_allow_html=True)

            if violations:
                st.error("Il deck presenta violazioni rispetto alla banlist GX Revival.")
                st.markdown(
                    "<div class='gx-mono'>" + "\n".join(f"- {v}" for v in violations) + "</div>",
                    unsafe_allow_html=True
                )
            else:
                st.success("Deck valido secondo la banlist GX Revival.")

            st.markdown("---")
            st.markdown('<div class="gx-section-title">Carte Premianti Trovate</div>', unsafe_allow_html=True)
            if rewarded_found:
                for name, val in rewarded_found:
                    st.write(f"- **{name}** (+{val:.2f})")
            else:
                st.write("Nessuna carta premiante rilevata nel Main Deck.")

            st.markdown("---")
            st.markdown('<div class="gx-section-title">Moltiplicatore Finale</div>', unsafe_allow_html=True)
            st.write(f"**Y totale:** {Y:.2f}")
            st.write(f"**M = 1 + Y = {M:.2f}x**")

            st.info(
                f"⚔️ In caso di vittoria del match, {player_name} otterrà **3 × {M:.2f} = {3*M:.2f} punti**.\n"
                f"In caso di sconfitta, il punteggio sarà **0 punti**."
            )

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------------------------------------------------
# TAB 2 – REGOLAMENTO
# ---------------------------------------------------------

with tab_rules:
    st.markdown('<div class="gx-card">', unsafe_allow_html=True)
    st.markdown("### 📜 Regolamento Ufficiale – Torneo GX Revival")

    st.markdown(
        """
**1. Formato delle Carte Ammesse**

- Sono ammesse tutte le carte stampate fino a **Marzo 2008**  
- Carte **Fusione** e **Rituale** incluse  
- Carte **Synchro escluse**  
- Carte post‑2008 ammesse solo se:
  - non sono game‑breaking  
  - non costituiscono il core del mazzo  
  - sono usate come supporto

L’organizzazione si riserva la valutazione finale sull’ammissibilità di carte post‑2008.

---

**2. Banlist GX Revival**

- **Proibite (0 copie)**: carte che generano vantaggi eccessivi o situazioni non interattive  
- **Limitate (1 copia)**: carte potenti ma gestibili  
- **Semilimitate (2 copie)**: carte forti ma non oppressive  

La lista completa è integrata nel sistema di controllo del Programma GX Revival.

---

**3. Carte Premianti e Moltiplicatore**

Alcune carte sono **premianti** e contribuiscono al valore **Y**:

- **Tier A** → +0.15  
- **Tier B** → +0.10  
- **Tier C** → +0.05  

Il moltiplicatore finale è:

> **M = 1 + Y**

Ogni carta premiante conta **una sola volta**, indipendentemente dal numero di copie.

---

**4. Modalità di Calcolo del Punteggio ⚔️**

- Ogni sfida è un **match al meglio delle 3** (Bo3), con siding consentito  
- Per vincere il match servono **almeno 2 duelli su 3**  

Punteggio:

- **Vittoria del match** → 3 punti × M  
- **Sconfitta del match** → 0 punti  

---

**5. Obblighi dei Partecipanti**

Ogni giocatore deve:

- Creare un account su **DuelingBook**  
- Inserire il proprio mazzo e scaricarlo in formato `.ydk`  
- Caricare il file nel **Programma GX Revival**  
- Verificare il deck prima dell’inizio del torneo  
- Accettare il moltiplicatore calcolato come parte del sistema di punteggio  
- Rispettare le regole di comportamento e fair play  

---

**6. Arbitraggio e Ruling**

Ogni incontro è supervisionato da un **Judge ufficiale** (umano o AI), incaricato di:

- verificare la corretta applicazione delle regole  
- dirimere dubbi sulle interazioni tra carte  
- garantire coerenza con lo spirito dell’era GX  

Esempio di ruling:
- *Tributo Torrenziale* non può essere attivato in risposta all’evocazione di un Recruiter.

Il giudizio del Judge è **vincolante**.

---

**7. Messaggio Conclusivo 🌟**

Il Torneo GX Revival è un omaggio all’era GX:  
non conta solo vincere, ma farlo con creatività, rispetto e passione.

Che i vostri deck raccontino chi siete come duellanti,  
e che ogni match sia un ricordo degno della Duel Academy.
        """
    )

    st.markdown('</div>', unsafe_allow_html=True)
