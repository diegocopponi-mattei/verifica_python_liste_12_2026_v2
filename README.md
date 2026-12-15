# Verifica Pratica di Python — Liste, Liste Parallele e File

## Come iniziare
1. Clicca sul pulsante verde **Use this template > Create a new repository** in alto a destra.
2. Assegna un nome al repository (es. `verifica-python-cognome`), impostalo su **Private** e clicca su **Create repository**.
3. Vai su **Settings > Collaborators** del tuo nuovo repository e aggiungi il docente come collaboratore.
4. Avvia l'ambiente di sviluppo cliccando su **Code > Codespaces > Create codespace on main**.

## Svolgimento e Regole
* Scrivi le tue soluzioni esclusivamente nel file `esercizi.py`, senza modificare le firme delle funzioni né cancellare le docstring iniziali.
* **Funzioni vietate:** non è consentito usare `min()`, `max()`, `sum()` e `sorted()`. Puoi invece usare i metodi delle liste (come `.append()`, `.remove()`, `.insert()`, `.split()`, `.join()`).
* **Commenti:** inserisci almeno **6 commenti** (`# ...`) nel codice per spiegare i passaggi logici principali.
* **Integrità:** non modificare `test_esercizi.py`, `conftest.py` o la cartella `.github/`, pena l'annullamento automatico della verifica.

## Test in locale e Consegna
* Per controllare il tuo punteggio in tempo reale prima di consegnare, apri il terminale in Codespaces ed esegui:
  ```bash
  pytest -v -s
