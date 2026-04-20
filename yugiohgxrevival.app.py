import streamlit as st
import json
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
        margin-bottom: 1.0rem;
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
# TITOLI + IMMAGINE
# ---------------------------------------------------------

st.markdown('<div class="title-gx">Yu‑Gi‑Oh! GX Revival – Deck Checker</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle-gx">Analisi deck, banlist dedicata, carte premianti e moltiplicatore personalizzato.</div>', unsafe_allow_html=True)

# immagine più piccola
st.image("header.png", width=420)

# ---------------------------------------------------------
# 1) CARICAMENTO DATABASE DA FILE LOCALE cards.json
# ---------------------------------------------------------

@st.cache_data(show_spinner=True)
def load_card_database_from_file():
    with open("cards.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    # struttura identica all'API: {"data": [ { "id": ..., "name": ... }, ... ]}
    id_to_name = {}
    if isinstance(data, dict) and "data" in data:
        for card in data["data"]:
            cid = str(card.get("id", "")).strip()
            name = card.get("name", "").strip()
            if cid and name:
                id_to_name[cid] = name
    else:
        # se è già una lista di carte
        for card in data:
            cid = str(card.get("id", "")).strip()
            name = card.get("name", "").strip()
            if cid and name:
                id_to_name[cid] = name
    return id_to_name

try:
    ID_TO_NAME = load_card_database_from_file()
    if not ID_TO_NAME:
        st.error("Il file cards.json è stato caricato ma non contiene dati validi.")
        st.stop()
    else:
        st.success(f"Database carte locale caricato correttamente ✅ ({len(ID_TO_NAME)} carte)")
except FileNotFoundError:
    st.error("File cards.json non trovato. Assicurati che sia nella stessa cartella di app.py.")
    st.stop()
except Exception as e:
    st.error(f"Errore nel caricamento di cards.json: {e}")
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
    if raw.isdigit():
        if raw in ID_TO_NAME:
            return ID_TO_NAME[raw]
        else:
            # ID non trovato nel database
            return f"[ID {raw} non trovato]"
    return raw

# ---------------------------------------------------------
# 5) GESTIONE STATO: DUE SCHERMATE
# ---------------------------------------------------------

if "analyzed" not in st.session_state:
    st.session_state["analyzed"] = False
if "report" not in st.session_state:
    st.session_state["report"] = ""
if "player_name" not in st.session_state:
    st.session_state["player_name"] = ""
if "deck_info" not in st.session_state:
    st.session_state["deck_info"] = {}

# ---------------------------------------------------------
# SCHERMATA 1 – NOME + CARICAMENTO
# ---------------------------------------------------------

if not st.session_state["analyzed"]:
    st.markdown('<div class="gx-card">', unsafe_allow_html=True)
    st.markdown('<div class="gx-section-title">Step 1 – Inserisci il nome e carica il deck</div>', unsafe_allow_html=True)

    with st.form("deck_form"):
        player_name = st.text_input("Nome giocatore", value=st.session_state["player_name"])
        uploaded = st.file_uploader("Carica un file .ydk da DuelingBook", type=["ydk"])
        submitted = st.form_submit_button("Analizza Deck 🔍")

    if submitted:
        if not player_name.strip():
            st.warning("Inserisci il nome del giocatore per procedere.")
        elif not uploaded:
            st.warning("Carica un file .ydk per procedere.")
        else:
            st.session_state["player_name"] = player_name.strip()
            text = uploaded.read().decode("utf-8", errors="ignore")
            main, extra, side = parse_ydk(text)

            if len(main) < 40:
                st.error("Il Main Deck contiene meno di 40 carte. Il formato richiede almeno 40 carte.")
            else:
                # Conversione ID → Nome
                main_names = [convert_id_or_name(c) for c in main]
                extra_names = [convert_id_or_name(c) for c in extra]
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

                # Costruzione report testuale curato
                report_lines = []
                report_lines.append("🃏 TORNEO GX REVIVAL – REPORT DECK")
                report_lines.append("")
                report_lines.append(f"Giocatore: {st.session_state['player_name']}")
                report_lines.append("")
                report_lines.append("=== STRUTTURA DECK ===")
                report_lines.append(f"Main Deck: {len(main_names)} carte")
                report_lines.append(f"Extra Deck: {len(extra_names)} carte")
                report_lines.append(f"Side Deck: {len(side_names)} carte")
                report_lines.append("")
                report_lines.append("=== MAIN DECK ===")
                for c in main_names:
                    report_lines.append(f"- {c}")
                report_lines.append("")
                report_lines.append("=== EXTRA DECK ===")
                if extra_names:
                    for c in extra_names:
                        report_lines.append(f"- {c}")
                else:
                    report_lines.append("- (nessuna carta)")
                report_lines.append("")
                report_lines.append("=== SIDE DECK ===")
                if side_names:
                    for c in side_names:
                        report_lines.append(f"- {c}")
                else:
                    report_lines.append("- (nessuna carta)")
                report_lines.append("")
                report_lines.append("=== BANLIST – VIOLAZIONI ===")
                if violations:
                    for v in violations:
                        report_lines.append(f"- {v}")
                else:
                    report_lines.append("Nessuna violazione rispetto alla banlist GX Revival.")
                report_lines.append("")
                report_lines.append("=== CARTE PREMIANTI ===")
                if rewarded_found:
                    for name, val in rewarded_found:
                        report_lines.append(f"- {name} (+{val:.2f})")
                else:
                    report_lines.append("Nessuna carta premiante rilevata nel Main Deck.")
                report_lines.append("")
                report_lines.append("=== MOLTIPLICATORE ===")
                report_lines.append(f"Y totale: {Y:.2f}")
                report_lines.append(f"M = 1 + Y = {M:.2f}x")
                report_lines.append("")
                report_lines.append("=== PUNTEGGIO MATCH ===")
                report_lines.append(f"In caso di vittoria del match: 3 × {M:.2f} = {3*M:.2f:.2f} punti")
                report_lines.append("In caso di sconfitta: 0 punti")

                report_text = "\n".join(report_lines)

                st.session_state["report"] = report_text
                st.session_state["deck_info"] = {
                    "main_len": len(main_names),
                    "extra_len": len(extra_names),
                    "side_len": len(side_names),
                    "violations": violations,
                    "forbidden_used": forbidden_used,
                    "limited_over": limited_over,
                    "semi_over": semi_over,
                    "rewarded_found": rewarded_found,
                    "Y": Y,
                    "M": M,
                }
                st.session_state["analyzed"] = True
                st.experimental_rerun()

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------------------------------------------------
# SCHERMATA 2 – RISULTATO + REPORT
# ---------------------------------------------------------

else:
    st.markdown('<div class="gx-card">', unsafe_allow_html=True)
    st.markdown('<div class="gx-section-title">Step 2 – Risultato Analisi</div>', unsafe_allow_html=True)

    info = st.session_state["deck_info"]
    player_name = st.session_state["player_name"]

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Giocatore", player_name)
    c2.metric("Main Deck", info["main_len"])
    c3.metric("Extra Deck", info["extra_len"])
    c4.metric("Side Deck", info["side_len"])

    pill_html = '<div style="margin-top:0.7rem;">'
    if info["forbidden_used"]:
        pill_html += f'<span class="pill pill-forbidden">Proibite: {len(info["forbidden_used"])}</span>'
    if info["limited_over"]:
        pill_html += f'<span class="pill pill-limited">Limitate oltre limite: {len(info["limited_over"])}</span>'
    if info["semi_over"]:
        pill_html += f'<span class="pill pill-semi">Semi-limitate oltre limite: {len(info["semi_over"])}</span>'
    pill_html += f'<span class="pill pill-mult">Moltiplicatore M: {info["M"]:.2f}x</span>'
    pill_html += '</div>'
    st.markdown(pill_html, unsafe_allow_html=True)

    if info["violations"]:
        st.error("Il deck presenta violazioni rispetto alla banlist GX Revival.")
    else:
        st.success("Deck valido secondo la banlist GX Revival.")

    st.markdown("---")
    st.markdown("#### Report completo")

    st.markdown(f"<div class='gx-mono'>{st.session_state['report']}</div>", unsafe_allow_html=True)

    st.download_button(
        label="📄 Scarica report come .txt",
        data=st.session_state["report"],
        file_name=f"{player_name.replace(' ', '_')}_GX_Revival_report.txt",
        mime="text/plain",
    )

    st.markdown("---")
    if st.button("🔁 Nuova analisi"):
        st.session_state["analyzed"] = False
        st.session_state["report"] = ""
        st.session_state["deck_info"] = {}
        st.experimental_rerun()

    st.markdown('</div>', unsafe_allow_html=True)
