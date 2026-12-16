import os
import pytest

# Mappa ogni test al suo indicatore (1..5) e al suo peso in punti (totale = 100)
STRUTTURA_VALUTAZIONE = {
    # --- Indicatore 1: Liste singole (Peso 4 -> max 20 pt) ---
    "test_indice_minimo_base": (1, 2),
    "test_indice_minimo_random": (1, 2),
    "test_conta_maggiori_di_base": (1, 2),
    "test_conta_maggiori_di_random": (1, 2),
    "test_calcola_differenza_estremi_base": (1, 2),
    "test_calcola_differenza_estremi_random": (1, 2),
    "test_sostituisci_prima_occorrenza_base": (1, 2),
    "test_sostituisci_prima_occorrenza_random": (1, 2),
    "test_rimuovi_a_indice_base": (1, 2),
    "test_rimuovi_a_indice_random": (1, 2),

    # --- Indicatore 2: Filtri e stringhe (Peso 2.4 -> max 12 pt) ---
    "test_somma_dispari_positivi_base": (2, 3),
    "test_somma_dispari_positivi_random": (2, 3),
    "test_conta_consonanti_base": (2, 3),
    "test_conta_consonanti_random": (2, 3),

    # --- Indicatore 3: Liste parallele (Peso 6 -> max 30 pt) ---
    "test_prodotto_piu_economico_base": (3, 5),
    "test_prodotto_piu_economico_random": (3, 5),
    "test_filtra_sotto_scorta_base": (3, 5),
    "test_filtra_sotto_scorta_random": (3, 5),
    "test_calcola_incasso_scontato_base": (3, 5),
    "test_calcola_incasso_scontato_random": (3, 5),

    # --- Indicatore 4: Gestione File (Peso 5.6 -> max 28 pt) ---
    "test_salva_dati_separati_base": (4, 7),
    "test_salva_dati_separati_random": (4, 7),
    "test_leggi_interi_da_file_base": (4, 7),
    "test_leggi_interi_da_file_random": (4, 7),

    # --- Indicatore 5: Qualità e vincoli (Peso 2 -> max 10 pt) ---
    "test_divieto_funzioni_builtin": (5, 4),
    "test_presenza_docstring": (5, 2),
    "test_presenza_commenti": (5, 4),
}

INDICATORI = {
    1: ("Liste singole", 4.0),
    2: ("Filtri e stringhe", 2.4),
    3: ("Liste parallele", 6.0),
    4: ("Gestione File", 5.6),
    5: ("Qualità e vincoli", 2.0),
}

risultati = {}


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and item.name in STRUTTURA_VALUTAZIONE:
        risultati[item.name] = rep.passed


def pytest_sessionfinish(session, exitstatus):
    punti_per_indicatore = {i: 0 for i in INDICATORI}

    righe_test = [
        "## Dettaglio Esecuzione Test",
        "| Indicatore | Test | Stato | Punti |",
        "| :---: | :--- | :---: | :---: |",
    ]

    for nome_test, (ind, max_punti) in STRUTTURA_VALUTAZIONE.items():
        superato = risultati.get(nome_test, False)
        if superato:
            punti_per_indicatore[ind] += max_punti
            stato = "Superato"
            punti_str = f"{max_punti} / {max_punti}"
        else:
            stato = "Fallito"
            punti_str = f"0 / {max_punti}"

        righe_test.append(f"| Ind. {ind} | `{nome_test}` | {stato} | {punti_str} |")

    righe_ind = [
        "\n## Riepilogo per Indicatori (Scala 0 - 5)",
        "| Indicatore | Valore (0-5) | Peso | Punti Ottenuti |",
        "| :--- | :---: | :---: | :---: |",
    ]

    punteggio_totale = 0
    valori_quinti = []

    for ind, (nome_ind, peso) in INDICATORI.items():
        punti = punti_per_indicatore[ind]
        punteggio_totale += punti
        voto_5 = round(punti / peso, 2)
        valori_quinti.append(f"{voto_5:.2f}")
        max_ind = round(5 * peso)
        righe_ind.append(
            f"| **{ind}. {nome_ind}** | **{voto_5:.2f} / 5** | {peso} | {punti} / {max_ind} |"
        )

    righe_ind.append(f"\n### Punteggio Finale: **{punteggio_totale} / 100**")
    righe_ind.append(f"Valori indicatori (0-5): {' | '.join(valori_quinti)}")

    testo_finale = "\n".join(righe_test + righe_ind)
    print("\n" + testo_finale + "\n")

    summary_file = os.getenv("GITHUB_STEP_SUMMARY")
    if summary_file:
        with open(summary_file, "a", encoding="utf-8") as f:
            f.write(testo_finale + "\n")
