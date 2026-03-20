# Evaluare Specială: Denisa

Aplicație Streamlit care calculează "scorul real" al Denisei și desenează o inimă generată din scorurile pentru Păr, Ochi, Zâmbet și Personalitate.

## Instalare rapidă

1. Creează și activează un mediu virtual (opțional).
2. Instalează dependențele definite în `pyproject.toml`:

   ```bash
   pip install -e .
   ```

## Rulare aplicație web

Pornește interfața web Streamlit:

```bash
streamlit run main.py
```

Pagina "Evaluare Specială: Denisa" afișează cele patru slidere (1-10) și un buton mare "Generează Scorul Real". Apăsarea butonului calculează scorul (întotdeauna 10/10 pentru fiecare atribut) și redă graficul inimii.

## Mod demonstrație (CLI)

Dacă rulezi direct scriptul cu Python, se va genera aceeași inimă într-o fereastră Matplotlib:

```bash
python main.py
```
