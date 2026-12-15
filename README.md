# Verifica Pratica di Python — Liste, Liste Parallele e File

## Come iniziare
1. Clicca sul pulsante verde **Use this template > Create a new repository** in alto a destra.
2. Assegna un nome al repository nel formato **`verifica2-cognome-nome`**, impostalo su **Private** e clicca su **Create repository**.
3. Vai su **Settings > Collaborators** del tuo nuovo repository e aggiungi il docente come collaboratore.
4. Avvia l'ambiente di sviluppo cliccando su **Code > Codespaces > Create codespace on main**.

## Svolgimento e Regole
* Scrivi le tue soluzioni esclusivamente nel file `esercizi.py`, senza modificare le firme delle funzioni né cancellare le docstring iniziali.
* **Funzioni vietate:** non è consentito usare `min()`, `max()`, `sum()` e `sorted()`. Puoi invece usare i metodi delle liste (come `.append()`, `.pop()`, `.split()`, `.join()`).
* **Commenti:** inserisci almeno **2 commenti significativi** (`# ...`) all'interno di ogni funzione (24 commenti totali) per spiegare i passaggi logici principali.
* **Integrità:** non modificare `test_esercizi.py`, `conftest.py` o la cartella `.github/`, pena l'annullamento automatico della verifica.

## Test in locale
Per controllare il tuo punteggio in tempo reale prima di consegnare, apri il terminale in Codespaces ed esegui:

    pytest -v -s

## Consegna
Per consegnare, salva i file ed esegui il commit e il push nel terminale:

    git add esercizi.py && git commit -m "Consegna" && git push

Potrai consultare il punteggio ufficiale nella scheda **Actions** del tuo repository su GitHub.

## Griglia di Valutazione (100 punti)
| Fascia | Esercizi / Criteri | Punti |
| :--- | :--- | :---: |
| **1. Liste singole** | `indice_minimo`, `conta_maggiori_di`, `calcola_differenza_estremi`, `sostituisci_prima_occorrenza`, `rimuovi_a_indice` (4 pt ciascuno) | **20** |
| **2. Filtri e stringhe** | `somma_dispari_positivi`, `conta_consonanti` (6 pt ciascuno) | **12** |
| **3. Liste parallele** | `prodotto_piu_economico`, `filtra_sotto_scorta`, `calcola_incasso_scontato` (10 pt ciascuno) | **30** |
| **4. Gestione File** | `salva_dati_separati`, `leggi_interi_da_file` (14 pt ciascuno) | **28** |
| **5. Qualità e vincoli** | Divieto built-in (4 pt), Docstring intatte (2 pt), Almeno 2 commenti per funzione (4 pt) | **10** |
| **Totale** | | **100** |
