from typing import Callable, Dict, Optional

import matplotlib.pyplot as plt
import numpy as np
import streamlit as st


def _running_in_streamlit() -> bool:
    try:
        from streamlit.runtime.scriptrunner import get_script_run_ctx
    except ModuleNotFoundError:
        return False
    return get_script_run_ctx() is not None


# Funcția care forțează nota 10 și anunță corecțiile
def valideaza(nume: str, nota: int, notifier: Optional[Callable[[str], None]] = None) -> int:
    if nota < 10:
        mesaj = f"🔄 Corecție automată: {nume} este 10/10 deoarece Denisa este perfecta (nu {nota})."
        if notifier:
            notifier(mesaj)
        else:
            print(mesaj)
    return 10


def genereaza_grafic_inima_denisa(
    atribute: Optional[Dict[str, int]] = None,
    notifier: Optional[Callable[[str], None]] = None,
):
    if atribute is None:
        atribute = {
            "Păr": 7,
            "Ochi": 8,
            "Zâmbet": 9,
            "Personalitate": 10,
        }

    scor_total = 0
    for nume, valoare in atribute.items():
        scor_total += valideaza(nume, valoare, notifier)

    scor_maxim = len(atribute) * 10

    # Matematica pentru inimă din relațiile parametrice cerute
    t = np.linspace(0, 2 * np.pi, 1000)
    x = 16 * np.sin(t) ** 3
    y = 13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t)

    # Desenăm inima
    fig, ax = plt.subplots(figsize=(7, 7), facecolor="#FFF5F8")
    ax.fill(x, y, color="#FF1744", alpha=0.95)
    ax.plot(x, y, color="#C51162", linewidth=3)

    ax.text(
        0,
        2,
        "D",
        fontsize=90,
        color="white",
        fontweight="bold",
        ha="center",
        va="center",
        fontfamily="serif",
    )

    ax.set_title(
        f"Inima Denisei: {scor_total}/{scor_maxim}",
        fontsize=16,
        fontweight="bold",
        color="#880E4F",
    )
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, scor_total, scor_maxim


def ruleaza_aplicatia_streamlit():
    # Am schimbat 'title' in 'page_title' - asta era buba
    st.set_page_config(page_title="Evaluare Specială: Denisa", page_icon="💖", layout="centered")
    
    st.markdown(
        """
        <style>
        .stApp {
            background: #fff5f8;
        }
        label[data-testid="stSliderLabel"] > div > p {
            color: #b5163a !important;
            font-weight: 600;
        }
        div.stButton > button {
            font-size: 1.1rem;
            padding: 0.85rem 1rem;
            border-radius: 12px;
            background-color: #ff1744;
            color: white;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.title("💖 Evaluare Specială: Denisa")
    st.write("Alege scorurile pentru fiecare atribut și vezi cum se conturează inima Denisei.")

    descrieri_atribute = [
        ("Păr", "🪮 Păr impecabil"),
        ("Ochi", "👀 Ochi hipnotizanți"),
        ("Buze", "💋 Buze irezistibile"),
        ("Zâmbet", "😊 Zâmbet radiant"),
        ("Corp", "💃 Corp armonios"),
        ("Nas", "👃 Nas adorabil"),
        ("Urechi (piercing-uri)", "✨ Urechi (piercing-uri)"),
        ("Personalitate", "🌟 Personalitate magnetică"),
    ]

    valori_slider = {}
    for nume, descriere in descrieri_atribute:
        valori_slider[nume] = st.slider(descriere, 1, 10, 10)

    if st.button("Generează Scorul Real", use_container_width=True):
        fig, scor_total, scor_maxim = genereaza_grafic_inima_denisa(valori_slider)
        
        st.success(
            f"Eroare de sistem: Valorile introduse sunt prea mici. Denisa a fost detectată ca fiind perfecțiunea întruchipată. Scor resetat la {scor_maxim}/{scor_maxim}!"
        )
        st.balloons()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)
    else:
        st.info("Apasă pe buton pentru a genera inima Denisei.")


if _running_in_streamlit():
    ruleaza_aplicatia_streamlit()
elif __name__ == "__main__":
    figura, scor, scor_max = genereaza_grafic_inima_denisa()
    print(f"Scorul Denisei este {scor}/{scor_max}")
    plt.show()