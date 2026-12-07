# Zapisanie kodu do pliku app.py (opcjonalne w Colab, przydatne do pobrania)
app_code = """
import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random

# Tytuł i opis aplikacji
st.set_page_config(page_title="Interaktywny Mikołaj", layout="centered")
st.title("🎄 Interaktywny Mikołaj w Streamlit")
st.write("Dostosuj wygląd Mikołaja za pomocą panelu bocznego!")

# ==========================================
# PANEL BOCZNY - INTERAKTYWNE KONTROLKI
# ==========================================
st.sidebar.header("⚙️ Ustawienia Mikołaja")

# 1. Kolor ubrania
kolor_stroju = st.sidebar.color_picker("Kolor stroju Mikołaja", "#d62828")

# 2. Kolor brody, wąsów i pompona
kolor_brody = st.sidebar.color_picker("Kolor brody i włosów", "#ffffff")

# 3. Czy rysować worek
pokaz_worek = st.sidebar.checkbox("Pokaż worek z prezentami", value=True)

# 4. Wskaźnik grzeczności wpływa na prezenty
grzecznosc = st.sidebar.slider("Jak grzeczny byłeś w tym roku? (%)", 0, 100, 75)

# Dynamiczne obliczanie liczby prezentów
if grzecznosc == 0:
    liczba_prezentow = 0
elif grzecznosc < 30:
    liczba_prezentow = 1
elif grzecznosc < 70:
    liczba_prezentow = 3
else:
    liczba_prezentow = 6

# Stałe parametry wizualne
KOLOR_TLA = "#0d1b2a"
KOLOR_SNIEGU = "#ffffff"
KOLOR_SKORY = "#ffcdb2"
KOLOR_WORKA = "#8d5524"
KOLOR_PASKA = "#1b1b1b"
KOLOR_KLAMRY = "#fcbf49"
LICZBA_PLATKOW = 80

# ==========================================
# FUNKCJE RYSUJĄCE
# ==========================================

def rysuj_tlo_i_choinki(ax):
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
            wierzcholki = [[x - szerokosc, y_dol], [x + szerokosc, y_dol], [x, y_dol + wysokosc]]
            trojkat = patches.Polygon(wierzcholki, closed=True, color="#2d6a4f", zorder=2)
            ax.add_patch(trojkat)

def rysuj_worek_i_prezenty(ax, pokaz, n_prezentow):
    if not pokaz:
        return

    # Rysowanie prezentów wystających z worka (zależy od grzeczności)
    kolory_prezentow = ["#3a86ff", "#ff007f", "#ffbe0b", "#fb5607", "#ff006e", "#8338ec"]
    random.seed(10) # powtarzalny układ prezentów
    
    for i in range(n_prezentow):
        px = 2.4 + (i * 0.25)
        py = -0.6 + (i * 0.15)
        rot = 10 + (i * 8)
        rozmiar = 0.6 + (random.random() * 0.4)
        kolor_pudelka = kolory_prezentow[i % len(kolory_prezentow)]
        
        # Pudełko
        prezent = patches.Rectangle((px, py), rozmiar, rozmiar, angle=rot, color=kolor_pudelka, zorder=2)
        ax.add_patch(prezent)
        
        # Wstążka na prezent (krzyżyk)
        wstazka = patches.Rectangle((px + rozmiar/2 - 0.05, py), 0.1, rozmiar, angle=rot, color=KOLOR_KLAMRY, zorder=3)
        ax.add_patch(wstazka)

    # Główny worek
    worek = patches.Ellipse((3.2, -2.5), width=3.2, height=4.2, angle=-15, color=KOLOR_WORKA, zorder=3)
    ax.add_patch(worek)

    # Związana góra worka
    gora_worka = patches.Polygon([[2.2, -0.8], [3.4, -0.5], [2.6, 0.3]], closed=True, color=KOLOR_WORKA, zorder=3)
    ax.add_patch(gora_worka)

    # Złota wstążka wiążąca worek
    wstazka_worka = patches.Rectangle((2.25, -0.75), 1.1, 0.2, angle=15, color=KOLOR_KLAMRY, zorder=4)
    ax.add_patch(wstazka_worka)

def rysuj_mikolaja(ax, kolor_stroju, kolor_brody):
    # --- NOGI I BUTY ---
    ax.add_patch(patches.Rectangle((-1.3, -4.5), 0.9, 1.5, color=kolor_stroju, zorder=3))
    ax.add_patch(patches.Rectangle((0.4, -4.5), 0.9, 1.5, color=kolor_stroju, zorder=3)) 
    ax.add_patch(patches.Rectangle((-1.6, -4.8), 1.2, 0.5, color=KOLOR_PASKA, zorder=4))
    ax.add_patch(patches.Rectangle((0.4, -4.8), 1.2, 0.5, color=KOLOR_PASKA, zorder=4))

    # --- TUŁÓW (KOLOR DYNAMICZNY) ---
    tulow = patches.Ellipse((0, -1.5), width=4.4, height=4.6, color=kolor_stroju, zorder=4)
    ax.add_patch(tulow)

    # Biały futrzany pasek pionowy
    ax.add_patch(patches.Rectangle((-0.3, -3.6), 0.6, 4.0, color=KOLOR_SNIEGU, zorder=5))

    # Czarny pas i złota klamra
    ax.add_patch(patches.Rectangle((-2.15, -1.8), 4.3, 0.55, color=KOLOR_PASKA, zorder=6))
    ax.add_patch(patches.Rectangle((-0.45, -1.9), 0.9, 0.75, fill=False, edgecolor=KOLOR_KLAMRY, linewidth=4, zorder=7))

    # --- RĘCE ---
    lewe_ramie = patches.Rectangle((-3.2, -0.5), 1.8, 0.85, angle=-25, color=kolor_stroju, zorder=3)
    ax.add_patch(lewe_ramie)
    ax.add_patch(patches.Circle((-3.3, 0.1), radius=0.45, color=KOLOR_SNIEGU, zorder=4))

    prawe_ramie = patches.Rectangle((1.5, -1.2), 1.8, 0.85, angle=-15, color=kolor_stroju, zorder=5)
    ax.add_patch(prawe_ramie)
    ax.add_patch(patches.Circle((3.2, -1.2), radius=0.45, color=KOLOR_SNIEGU, zorder=6))

    # --- GŁOWA I TWARZ ---
    glowa = patches.Circle((0, 1.6), radius=1.2, color=KOLOR_SKORY, zorder=5)
    ax.add_patch(glowa)
    ax.add_patch(patches.Circle((-0.4, 1.85), radius=0.12, color=KOLOR_PASKA, zorder=7))
    ax.add_patch(patches.Circle((0.4, 1.85), radius=0.12, color=KOLOR_PASKA, zorder=7))
    ax.add_patch(patches.Circle((0, 1.55), radius=0.2, color="#e63946", zorder=8))

    # --- BRODA I WĄSY (KOLOR DYNAMICZNY) ---
    broda_glowna = patches.Circle((0, 0.4), radius=1.35, color=kolor_brody, zorder=6)
    ax.add_patch(broda_glowna)

    for kat_x in [-0.9, -0.5, 0.5, 0.9]:
        kepka = patches.Circle((kat_x, 0.9), radius=0.55, color=kolor_brody, zorder=6)
        ax.add_patch(kepka)

    ax.add_patch(patches.Ellipse((-0.45, 1.25), width=0.9, height=0.4, angle=15, color=kolor_brody, zorder=7))
    ax.add_patch(patches.Ellipse((0.45, 1.25), width=0.9, height=0.4, angle=-15, color=kolor_brody, zorder=7))

    # --- CZAPKA MIKOŁAJA ---
    czapka_wierzcholki = [[-1.25, 2.3], [1.25, 2.3], [0.4, 4.8]]
    czapka = patches.Polygon(czapka_wierzcholki, closed=True, color=kolor_stroju, zorder=6)
    ax.add_patch(czapka)

    otok = patches.FancyBboxPatch((-1.3, 2.1), 2.6, 0.5, boxstyle="round,pad=0.1", color=KOLOR_SNIEGU, zorder=7)
    ax.add_patch(otok)

    # Pompon przyjmuje kolor brody/włosów
    pompon = patches.Circle((0.4, 4.9), radius=0.4, color=kolor_brody, zorder=7)
    ax.add_patch(pompon)

def rysuj_snieg(ax, ilosc):
    random.seed(42)
    for i in range(ilosc):
        x = random.uniform(-9.5, 9.5)
        y = random.uniform(-4.5, 9.5)
        rozmiar = random.uniform(0.05, 0.16)
        przezroczystosc = 0.9 if i % 2 == 0 else 0.45
        platek = patches.Circle((x, y), radius=rozmiar, color=KOLOR_SNIEGU, alpha=przezroczystosc, zorder=10)
        ax.add_patch(platek)

# ==========================================
# GENEROWANIE I WYŚWIETLANIE WYKRESU
# ==========================================
fig, ax = plt.subplots(figsize=(8, 8))
fig.patch.set_facecolor(KOLOR_TLA)
ax.set_facecolor(KOLOR_TLA)

ax.set_aspect('equal')
ax.set_xlim(-10, 10)
ax.set_ylim(-6, 10)
ax.axis('off')

rysuj_tlo_i_choinki(ax)
rysuj_worek_i_prezenty(ax, pokaz_worek, liczba_prezentow)
rysuj_mikolaja(ax, kolor_stroju, kolor_brody)
rysuj_snieg(ax, LICZBA_PLATKOW)

# Dynamiczny tekst w zależności od grzeczności
if grzecznosc < 30:
    napis = "Trzeba być grzeczniejszym! 😈"
elif grzecznosc < 70:
    napis = "Wesołych Świąt! 🎄"
else:
    napis = "Prezenty dla Super Grzecznych! 🎁"

ax.text(0, 7.8, napis, fontsize=24, fontweight='bold',
        color=KOLOR_KLAMRY, ha='center', va='center', family='serif', zorder=11)

plt.tight_layout()

# Wyświetlenie rysunku w Streamlit
st.pyplot(fig)

# Informacja tekstowa pod spodem
st.info(f"Wskaźnik grzeczności: {grzecznosc}%. Liczba prezentów w worku: {liczba_prezentow}!")
"""

# Zapis do pliku do pobrania w środowisku Colab
with open("app.py", "w", encoding="utf-8") as f:
    f.write(app_code)

print("Aplikacja Streamlit została wygenerowana w pliku app.py!")
