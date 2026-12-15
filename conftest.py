import os
import pytest

PUNTEGGI_TEST = {
    # --- Fascia 1: Liste singole (4 punti ciascuno = 20 punti) ---
    "test_indice_minimo_base": 2,
    "test_indice_minimo_random": 2,

    "test_conta_maggiori_di_base": 2,
    "test_conta_maggiori_di_random": 2,

    "test_calcola_differenza_estremi_base": 2,
    "test_calcola_differenza_estremi_random": 2,

    "test_sostituisci_prima_occorrenza_base": 2,
    "test_sostituisci_prima_occorrenza_random": 2,

    "test_rimuovi_a_indice_base": 2,
    "test_rimuovi_a_indice_random": 2,

    # --- Fascia 2: Filtri e stringhe (6 punti ciascuno = 12 punti) ---
    "test_somma_dispari_positivi_base": 3,
    "test_somma_dispari_positivi_random": 3,

    "test_conta_consonanti_base": 3,
    "test_conta_consonanti_random": 3,

    # --- Fascia 3: Liste parallele (10 punti ciascuno = 30 punti) ---
    "test_prodotto_piu_economico_base": 5,
    "test_prodotto_piu_economico_random": 5,

    "test_filtra_sotto_scorta_base": 5,
    "test_filtra_sotto_scorta_random": 5,

    "test_calcola_incasso_scontato_base": 5,
    "test_calcola_incasso_scontato_random": 5,

    # --- Fascia 4: Gestione File (15 punti ciascuno = 30 punti) ---
    "test_salva_dati_separati_base": 7,
    "test_salva_dati_separati_random": 8,

    "test_leggi_interi_da_file_base": 7,
    "test_leggi_interi_da_file_random": 8,

    # --- Qualità del codice e vincoli (8 punti) ---
    "test_divieto_funzioni_builtin": 4,
    "test_presenza_docstring": 2,
    "test_presenza_commenti": 2,
}

risultati = {}

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call":
        nome_test = item.name
        if nome_test in PUNTEGGI_TEST:
            risultati[nome_test] = (rep.passed, PUNTEGGI_TEST[nome_test])

def pytest_sessionfinish(session, exitstatus):
    punteggio_totale = 0
    righe_report = [
        "## Risultato Verifica Python",
        "| Criterio / Test | Stato | Punti |",
        "| :--- | :---: | :---: |"
    ]

    for nome_test, max_punti in PUNTEGGI_TEST.items():
        superato, _ = risultati.get(nome_test, (False, max_punti))
        if superato:
            punteggio_totale += max_punti
            stato = "Superato"
            punti_ottenuti = f"{max_punti} / {max_punti}"
        else:
            stato = "Fallito"
            punti_ottenuti = f"0 / {max_punti}"
        
        righe_report.append(f"| `{nome_test}` | {stato} | {punti_ottenuti} |")

    righe_report.append(f"\n### Punteggio Finale: **{punteggio_totale} / 100**")
    testo_finale = "\n".join(righe_report)

    print("\n" + testo_finale + "\n")

    summary_file = os.getenv("GITHUB_STEP_SUMMARY")
    if summary_file:
        with open(summary_file, "a", encoding="utf-8") as f:
            f.write(testo_finale + "\n")
