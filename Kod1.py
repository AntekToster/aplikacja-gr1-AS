import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random

# ==========================================
# KONFIGURACJA STRONY STREAMLIT
# ==========================================
st.set_page_config(page_title="Kreator Świętego Mikołaja", page_icon="🎅", layout="centered")

# ==========================================
# STAŁE KOLORY POMOCNICZE
# ==========================================
KOLOR_SNIEGU = "#ffffff"       # Biały śnieg i futro
KOLOR_SKORY = "#ffcdb2"        # Odcień skóry
KOLOR_PASKA = "#1b1b1b"        # Czarny pas i buty
KOLOR_KLAMRY = "#fcbf49"       # Złota klamra i wstążki

# ==========================================
# FUNKCJE RYSUJĄCE (ROZBUDOWANE Z WERSJI COLAB)
# ==========================================

def rysuj_tlo_i_choinki(ax):
    """Rysuje podłoże ze śniegu oraz kilka choinek w tle za pomocą pętli."""
    podloze = patches.Rectangle((-10, -10), 20, 6, color=KOLOR_SNIEGU, zorder=1)
    ax.add_patch(podloze)

    pozycje_choinek = [-7.5, -5.0, 5.5, 8.0]

    for x in pozycje_choinek:
        if x > 0:
            skala = 0.8
            y_baza = -4.2
        else:
            skala = 1.1
            y_baza = -4.5

        pien = patches.Rectangle((x - 0.2 * skala, y_baza), 0.4 * skala, 0.8 * skala, color="#5c4033", zorder=2)
        ax.add_patch(pien)

        for pietro in range(3):
            y_dol = y_baza + 0.6 * skala + (pietro * 0.9 * skala)
            szerokosc = (1.6 - pietro * 0.35) * skala
            wysokosc = 1.4 * skala
            wierzcholki = [
                [x - szerokosc, y_dol],
                [x + szerokosc, y_dol],
                [x, y_dol + wysokosc]
            ]
            trojkat = patches.Polygon(wierzcholki, closed=True, color="#2d6a4f", zorder=2)
            ax.add_patch(trojkat)


def rysuj_worek_i_prezenty(ax, kolor_worka, styl_worka, poziom_grzecznosci):
    """Rysuje worek (w wybranym stylu) oraz liczbę prezentów zależną od grzeczności."""
    # Rozmiar worka rośnie lekko wraz z liczbą prezentów
    skala_worka = 0.85 + (poziom_grzecznosci * 0.03)

    if styl_worka == "Klasyczny (okrągły)":
        worek = patches.Ellipse((3.3, -2.5), width=3.2 * skala_worka, height=4.2 * skala_worka,
                                angle=-15, color=kolor_worka, zorder=3)
        ax.add_patch(worek)
    elif styl_worka == "Pękaty (prostokątny)":
        worek = patches.FancyBboxPatch((1.9, -4.3), 2.8 * skala_worka, 3.6 * skala_worka,
                                       boxstyle="round,pad=0.3", color=kolor_worka, zorder=3)
        ax.add_patch(worek)
    else:  # "Złota sakwa"
        worek = patches.Polygon([[1.8, -4.4], [4.9, -4.4], [4.2, -0.8], [2.4, -0.8]],
                                closed=True, color=kolor_worka, zorder=3)
        ax.add_patch(worek)

    # Związana góra worka (trójkąt) i wstążka
    gora_worka = patches.Polygon([[2.2, -0.8], [3.4, -0.5], [2.6, 0.3]], closed=True, color=kolor_worka, zorder=3)
    ax.add_patch(gora_worka)
    wstazka = patches.Rectangle((2.25, -0.75), 1.1, 0.2, angle=15, color=KOLOR_KLAMRY, zorder=4)
    ax.add_patch(wstazka)

    # Lista zdefiniowanych prezentów (x, y, szer, wys, kolor_pudelka, kolor_wstazki, zorder)
    pula_prezentow = [
        (2.8, -0.5, 1.0, 1.0, "#3a86ff", "#ffbe0b", 2),   # Wystający z worka
        (4.3, -4.5, 1.2, 1.1, "#e63946", "#ffffff", 5),   # Duży czerwony obok worka
        (5.6, -4.5, 0.9, 0.8, "#2a9d8f", "#fcbf49", 5),   # Zielony po prawej
        (4.6, -3.4, 0.8, 0.7, "#8338ec", "#ffffff", 5),   # Fioletowy na czerwonym
        (1.6, -4.6, 0.9, 0.7, "#ff9f1c", "#d62828", 6),   # Pomarańczowy z przodu
        (2.6, -4.7, 1.1, 0.6, "#06d6a0", "#1b1b1b", 6),   # Miętowy u podnóża worka
        (5.5, -3.7, 0.7, 0.7, "#ff006e", "#ffbe0b", 5),   # Różowy na zielonym
        (3.8, -4.7, 0.8, 0.8, "#4cc9f0", "#d62828", 6),   # Błękitny z przodu
        (2.1, -0.3, 0.8, 0.8, "#fb5607", "#ffffff", 2),   # Drugi wystający z worka
        (4.7, -2.7, 0.6, 0.6, "#ffbe0b", "#d62828", 5)    # Mały złoty na szczycie stosu
    ]

    # Obsługa skrajnego niegrzecznego zachowania (0/10) -> zamiast prezentów pojawia się rózga!
    if poziom_grzecznosci == 0:
        # Rózga (gałązki wystające z worka)
        for kat in [-10, 0, 12]:
            galazka = patches.Rectangle((2.6, -0.6), 0.12, 1.8, angle=kat, color="#5c4033", zorder=2)
            ax.add_patch(galazka)
    else:
        # Pętla rysująca tyle prezentów, ile wynosi poziom grzeczności (od 1 do 10)
        for i in range(poziom_grzecznosci):
            px, py, pw, ph, kol_pud, kol_wst, z = pula_prezentow[i]
            # Pudełko
            ax.add_patch(patches.Rectangle((px, py), pw, ph, color=kol_pud, zorder=z))
            # Pionowa wstążka na prezencie
            ax.add_patch(patches.Rectangle((px + pw * 0.42, py), pw * 0.16, ph, color=kol_wst, zorder=z + 0.1))
            # Pozioma wstążka na prezencie
            ax.add_patch(patches.Rectangle((px, py + ph * 0.42), pw, ph * 0.16, color=kol_wst, zorder=z + 0.1))


def rysuj_mikolaja(ax, kolor_ubrania, kolor_wlosow_brody, styl_brody, styl_wlosow):
    """Rysuje postać Świętego Mikołaja z możliwością personalizacji stroju, włosów i brody."""
    # --- NOGI I BUTY ---
    ax.add_patch(patches.Rectangle((-1.3, -4.5), 0.9, 1.5, color=kolor_ubrania, zorder=3))
    ax.add_patch(patches.Rectangle((0.4, -4.5), 0.9, 1.5, color=kolor_ubrania, zorder=3))
    ax.add_patch(patches.Rectangle((-1.6, -4.8), 1.2, 0.5, color=KOLOR_PASKA, zorder=4))
    ax.add_patch(patches.Rectangle((0.4, -4.8), 1.2, 0.5, color=KOLOR_PASKA, zorder=4))

    # --- TUŁÓW ---
    tulow = patches.Ellipse((0, -1.5), width=4.4, height=4.6, color=kolor_ubrania, zorder=4)
    ax.add_patch(tulow)
    ax.add_patch(patches.Rectangle((-0.3, -3.6), 0.6, 4.0, color=KOLOR_SNIEGU, zorder=5))

    # Pas i klamra
    ax.add_patch(patches.Rectangle((-2.15, -1.8), 4.3, 0.55, color=KOLOR_PASKA, zorder=6))
    ax.add_patch(patches.Rectangle((-0.45, -1.9), 0.9, 0.75, fill=False, edgecolor=KOLOR_KLAMRY, linewidth=4, zorder=7))

    # --- RĘCE ---
    lewe_ramie = patches.Rectangle((-3.2, -0.5), 1.8, 0.85, angle=-25, color=kolor_ubrania, zorder=3)
    ax.add_patch(lewe_ramie)
    ax.add_patch(patches.Circle((-3.3, 0.1), radius=0.45, color=KOLOR_SNIEGU, zorder=4))

    prawe_ramie = patches.Rectangle((1.5, -1.2), 1.8, 0.85, angle=-15, color=kolor_ubrania, zorder=5)
    ax.add_patch(prawe_ramie)
    ax.add_patch(patches.Circle((3.2, -1.2), radius=0.45, color=KOLOR_SNIEGU, zorder=6))

    # --- WŁOSY (ZA GŁOWĄ / PO BOKACH) ---
    if styl_wlosow == "Bujne loki po bokach":
        for wx, wy in [(-1.25, 1.8), (-1.35, 1.3), (1.25, 1.8), (1.35, 1.3)]:
            ax.add_patch(patches.Circle((wx, wy), radius=0.45, color=kolor_wlosow_brody, zorder=4.5))
    elif styl_wlosow == "Długie do ramion":
        ax.add_patch(patches.FancyBboxPatch((-1.55, 0.2), 3.1, 1.9, boxstyle="round,pad=0.15",
                                            color=kolor_wlosow_brody, zorder=4.5))
    # Dla opcji "Krótkie (schowane pod czapką)" nie dodajemy wystających włosów

    # --- GŁOWA I TWARZ ---
    glowa = patches.Circle((0, 1.6), radius=1.2, color=KOLOR_SKORY, zorder=5)
    ax.add_patch(glowa)
    ax.add_patch(patches.Circle((-0.4, 1.85), radius=0.12, color=KOLOR_PASKA, zorder=7))
    ax.add_patch(patches.Circle((0.4, 1.85), radius=0.12, color=KOLOR_PASKA, zorder=7))
    ax.add_patch(patches.Circle((0, 1.55), radius=0.2, color="#e63946", zorder=8))

    # --- BRODA I WĄSY ---
    if styl_brody == "Puszysta (klasyczna)":
        broda_glowna = patches.Circle((0, 0.4), radius=1.35, color=kolor_wlosow_brody, zorder=6)
        ax.add_patch(broda_glowna)
        for kat_x in [-0.9, -0.5, 0.5, 0.9]:
            kepka = patches.Circle((kat_x, 0.9), radius=0.55, color=kolor_wlosow_brody, zorder=6)
            ax.add_patch(kepka)
    elif styl_brody == "Długa spiczasta":
        broda_trojkat = patches.Polygon([[-1.25, 1.1], [1.25, 1.1], [0, -1.6]],
                                        closed=True, color=kolor_wlosow_brody, zorder=6)
        ax.add_patch(broda_trojkat)
        ax.add_patch(patches.Circle((0, 0.75), radius=0.95, color=kolor_wlosow_brody, zorder=6))
    elif styl_brody == "Krótka (hipsterska)":
        broda_krotka = patches.Ellipse((0, 0.8), width=2.2, height=1.3, color=kolor_wlosow_brody, zorder=6)
        ax.add_patch(broda_krotka)

    # Wąsy (dopasowane kolorem do brody)
    ax.add_patch(patches.Ellipse((-0.45, 1.25), width=0.9, height=0.4, angle=15, color=kolor_wlosow_brody, zorder=7))
    ax.add_patch(patches.Ellipse((0.45, 1.25), width=0.9, height=0.4, angle=-15, color=kolor_wlosow_brody, zorder=7))

    # --- CZAPKA MIKOŁAJA ---
    czapka_wierzcholki = [[-1.25, 2.3], [1.25, 2.3], [0.4, 4.8]]
    czapka = patches.Polygon(czapka_wierzcholki, closed=True, color=kolor_ubrania, zorder=6)
    ax.add_patch(czapka)

    otok = patches.FancyBboxPatch((-1.3, 2.1), 2.6, 0.5, boxstyle="round,pad=0.1", color=KOLOR_SNIEGU, zorder=7)
    ax.add_patch(otok)

    pompon = patches.Circle((0.4, 4.9), radius=0.4, color=KOLOR_SNIEGU, zorder=7)
    ax.add_patch(pompon)


def rysuj_snieg(ax, ilosc):
    """Generuje losowe płatki śniegu na całym obszarze rysunku."""
    random.seed(42)

    for i in range(ilosc):
        x = random.uniform(-9.5, 9.5)
        y = random.uniform(-4.5, 9.5)
        rozmiar = random.uniform(0.05, 0.16)

        if i % 2 == 0:
            przezroczystosc = 0.9
        else:
            przezroczystosc = 0.45

        platek = patches.Circle((x, y), radius=rozmiar, color=KOLOR_SNIEGU, alpha=przezroczystosc, zorder=10)
        ax.add_patch(platek)


def stworz_kartke_swiateczna(kolor_tla, liczba_platkow, imie, kolor_ubrania,
                            kolor_worka, styl_worka, kolor_wlosow_brody,
                            styl_brody, styl_wlosow, poziom_grzecznosci):
    """Buduje obiekt Figure z rysunkiem Mikołaja i zwraca go do wyświetlenia w Streamlit."""
    fig, ax = plt.subplots(figsize=(8, 8))
    fig.patch.set_facecolor(kolor_tla)
    ax.set_facecolor(kolor_tla)

    ax.set_aspect('equal')
    ax.set_xlim(-10, 10)
    ax.set_ylim(-6, 10)
    ax.axis('off')

    # Wywołanie funkcji składowych
    rysuj_tlo_i_choinki(ax)
    rysuj_worek_i_prezenty(ax, kolor_worka, styl_worka, poziom_grzecznosci)
    rysuj_mikolaja(ax, kolor_ubrania, kolor_wlosow_brody, styl_brody, styl_wlosow)
    rysuj_snieg(ax, liczba_platkow)

    # Personalizacja napisu na podstawie wpisanego imienia
    if imie.strip():
        tekst_zyczen = f"Wesołych Świąt, {imie.strip()}!"
    else:
        tekst_zyczen = "Wesołych Świąt!"

    ax.text(0, 7.8, tekst_zyczen, fontsize=24, fontweight='bold',
            color=KOLOR_KLAMRY, ha='center', va='center', family='serif', zorder=11)

    plt.tight_layout()
    return fig


# ==========================================
# INTERFEJS UŻYTKOWNIKA STREAMLIT
# ==========================================
st.title("🎅 Kreator Świętego Mikołaja")
st.write("Skonfiguruj wygląd Mikołaja, jego worka oraz określ poziom grzeczności, aby zobaczyć ile prezentów przyniesie!")

# Panel boczny z kontrolkami
st.sidebar.header("1. Życzenia i sceneria")
imie_uzytkownika = st.sidebar.text_input("Dla kogo jest kartka?", value="", placeholder="np. Aniu, Bartku...")
wybrany_kolor_tla = st.sidebar.color_picker("Kolor nieba (tła)", value="#0d1b2a")
liczba_platkow_suwak = st.sidebar.slider("Liczba płatków śniegu", min_value=0, max_value=250, value=80, step=10)

st.sidebar.header("2. Wygląd Mikołaja")
wybrany_kolor_ubrania = st.sidebar.color_picker("Kolor stroju i czapki", value="#d62828")
wybrany_kolor_zarostu = st.sidebar.color_picker("Kolor włosów i brody", value="#ffffff")
wybrany_styl_wlosow = st.sidebar.selectbox(
    "Fryzura (włosy)",
    ["Bujne loki po bokach", "Długie do ramion", "Krótkie (schowane pod czapką)"]
)
wybrany_styl_brody = st.sidebar.selectbox(
    "Kształt brody",
    ["Puszysta (klasyczna)", "Długa spiczasta", "Krótka (hipsterska)"]
)

st.sidebar.header("3. Worek i prezenty")
wybrany_styl_worka = st.sidebar.selectbox(
    "Kształt worka",
    ["Klasyczny (okrągły)", "Pękaty (prostokątny)", "Złota sakwa"]
)
wybrany_kolor_worka = st.sidebar.color_picker("Kolor worka", value="#8d5524")

poziom_grzecznosci = st.sidebar.slider(
    "Poziom grzeczności w tym roku (0–10)",
    min_value=0,
    max_value=10,
    value=5,
    help="0 = rózga zamiast prezentów! Im wyższa wartość, tym więcej paczek."
)

# Komunikat informacyjny pod paskiem bocznym w zależności od grzeczności
if poziom_grzecznosci == 0:
    st.sidebar.warning("Oj! Przy grzeczności 0 w worku jest tylko rózga!")
elif poziom_grzecznosci < 5:
    st.sidebar.info(f"Liczba prezentów: {poziom_grzecznosci}. Zawsze mogło być lepiej!")
else:
    st.sidebar.success(f"Świetnie! Liczba prezentów: {poziom_grzecznosci}!")

# Wygenerowanie obiektu figury i wyświetlenie w Streamlit
figura = stworz_kartke_swiateczna(
    kolor_tla=wybrany_kolor_tla,
    liczba_platkow=liczba_platkow_suwak,
    imie=imie_uzytkownika,
    kolor_ubrania=wybrany_kolor_ubrania,
    kolor_worka=wybrany_kolor_worka,
    styl_worka=wybrany_styl_worka,
    kolor_wlosow_brody=wybrany_kolor_zarostu,
    styl_brody=wybrany_styl_brody,
    styl_wlosow=wybrany_styl_wlosow,
    poziom_grzecznosci=poziom_grzecznosci
)

st.pyplot(figura)
plt.close(figura)
