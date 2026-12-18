import ast
import inspect
import os
import random
import string
import pytest
import esercizi

# Funzioni built-in vietate nell'Indicatore 5
BUILTIN_VIETATE = {"min", "max", "sum", "sorted"}


def controlla_implementata(func):
    """
    Fallisce il test senza traceback se il corpo della funzione contiene solo
    docstring, commenti (# TODO...) e/o pass / ...
    """
    try:
        sorgente = inspect.getsource(func)
        albero = ast.parse(sorgente)
        funzione_ast = albero.body[0]
    except Exception:
        return  # Se non riesce a leggere il sorgente, lascia proseguire il test normale

    istruzioni_reali = []
    for idx, stmt in enumerate(funzione_ast.body):
        if (
            idx == 0
            and isinstance(stmt, ast.Expr)
            and isinstance(stmt.value, ast.Constant)
            and isinstance(stmt.value.value, str)
        ):
            continue  # docstring
        if isinstance(stmt, ast.Pass):
            continue  # pass
        if (
            isinstance(stmt, ast.Expr)
            and isinstance(stmt.value, ast.Constant)
            and stmt.value.value is Ellipsis
        ):
            continue  # ...
        istruzioni_reali.append(stmt)

    if not istruzioni_reali:
        pytest.fail(f"Funzione '{func.__name__}' non ancora implementata.", pytrace=False)


def _ottieni_funzioni_esercizi():
    """Restituisce la lista di nodi AST delle funzioni definite in esercizi.py."""
    with open(esercizi.__file__, "r", encoding="utf-8") as f:
        albero = ast.parse(f.read())
    return [n for n in albero.body if isinstance(n, ast.FunctionDef)]


# ==============================================================================
# INDICATORE 1: Liste singole (Peso 4 -> max 20 pt)
# ==============================================================================

def test_indice_minimo_base():
    controlla_implementata(esercizi.indice_minimo)
    assert esercizi.indice_minimo([5, 2, 8, 1, 9]) == 3
    assert esercizi.indice_minimo([10, 20, 30]) == 0
    assert esercizi.indice_minimo([-3, -7, -1]) == 1
    assert esercizi.indice_minimo([]) is None


def test_indice_minimo_random():
    controlla_implementata(esercizi.indice_minimo)
    for _ in range(15):
        n = random.randint(1, 20)
        dati = [random.randint(-100, 100) for _ in range(n)]
        atteso = dati.index(min(dati))
        assert esercizi.indice_minimo(dati.copy()) == atteso


def test_conta_maggiori_di_base():
    controlla_implementata(esercizi.conta_maggiori_di)
    assert esercizi.conta_maggiori_di([1, 5, 8, 3, 10], 4) == 3
    assert esercizi.conta_maggiori_di([1, 2, 3], 5) == 0
    assert esercizi.conta_maggiori_di([], 0) == 0


def test_conta_maggiori_di_random():
    controlla_implementata(esercizi.conta_maggiori_di)
    for _ in range(15):
        dati = [random.randint(-50, 50) for _ in range(random.randint(0, 20))]
        soglia = random.randint(-50, 50)
        atteso = len([x for x in dati if x > soglia])
        assert esercizi.conta_maggiori_di(dati.copy(), soglia) == atteso


def test_calcola_differenza_estremi_base():
    controlla_implementata(esercizi.calcola_differenza_estremi)
    assert esercizi.calcola_differenza_estremi([10, 2, 8, 25, 4]) == 23
    assert esercizi.calcola_differenza_estremi([5, 5, 5]) == 0
    assert esercizi.calcola_differenza_estremi([-10, -2, -5]) == 8
    assert esercizi.calcola_differenza_estremi([]) is None


def test_calcola_differenza_estremi_random():
    controlla_implementata(esercizi.calcola_differenza_estremi)
    for _ in range(15):
        dati = [random.randint(-100, 100) for _ in range(random.randint(1, 20))]
        atteso = max(dati) - min(dati)
        assert esercizi.calcola_differenza_estremi(dati.copy()) == atteso


def test_sostituisci_prima_occorrenza_base():
    controlla_implementata(esercizi.sostituisci_prima_occorrenza)
    assert esercizi.sostituisci_prima_occorrenza([1, 2, 3, 2, 4], 2, 99) == [1, 99, 3, 2, 4]
    assert esercizi.sostituisci_prima_occorrenza([1, 2, 3], 5, 99) == [1, 2, 3]
    assert esercizi.sostituisci_prima_occorrenza([], 1, 2) == []


def test_sostituisci_prima_occorrenza_random():
    controlla_implementata(esercizi.sostituisci_prima_occorrenza)
    for _ in range(15):
        dati = [random.randint(0, 10) for _ in range(random.randint(1, 15))]
        vecchio = random.randint(0, 10)
        nuovo = random.randint(100, 200)
        atteso = dati.copy()
        if vecchio in atteso:
            atteso[atteso.index(vecchio)] = nuovo
        assert esercizi.sostituisci_prima_occorrenza(dati.copy(), vecchio, nuovo) == atteso


def test_rimuovi_a_indice_base():
    controlla_implementata(esercizi.rimuovi_a_indice)
    assert esercizi.rimuovi_a_indice([10, 20, 30, 40], 1) == [10, 30, 40]
    assert esercizi.rimuovi_a_indice([10, 20, 30], 0) == [20, 30]
    assert esercizi.rimuovi_a_indice([10, 20, 30], 5) == [10, 20, 30]
    assert esercizi.rimuovi_a_indice([10, 20, 30], -1) == [10, 20, 30]


def test_rimuovi_a_indice_random():
    controlla_implementata(esercizi.rimuovi_a_indice)
    for _ in range(15):
        dati = [random.randint(-50, 50) for _ in range(random.randint(0, 15))]
        idx = random.randint(-2, len(dati) + 2)
        atteso = dati.copy()
        if 0 <= idx < len(atteso):
            atteso.pop(idx)
        assert esercizi.rimuovi_a_indice(dati.copy(), idx) == atteso


# ==============================================================================
# INDICATORE 2: Filtri e stringhe (Peso 3 -> max 15 pt)
# ==============================================================================

def test_somma_dispari_positivi_base():
    controlla_implementata(esercizi.somma_dispari_positivi)
    assert esercizi.somma_dispari_positivi([1, 2, 3, -5, 4, 7]) == 11
    assert esercizi.somma_dispari_positivi([2, 4, -3, 0]) == 0
    assert esercizi.somma_dispari_positivi([]) == 0


def test_somma_dispari_positivi_random():
    controlla_implementata(esercizi.somma_dispari_positivi)
    for _ in range(15):
        dati = [random.randint(-50, 50) for _ in range(random.randint(0, 20))]
        atteso = sum(x for x in dati if x > 0 and x % 2 != 0)
        assert esercizi.somma_dispari_positivi(dati.copy()) == atteso


def test_conta_consonanti_base():
    controlla_implementata(esercizi.conta_consonanti)
    assert esercizi.conta_consonanti("Ciao Mondo!") == 5
    assert esercizi.conta_consonanti("AEIOU aeiou 123 !?") == 0
    assert esercizi.conta_consonanti("Ciao 123!") == 1
    assert esercizi.conta_consonanti("") == 0


def test_conta_consonanti_random():
    controlla_implementata(esercizi.conta_consonanti)
    alfabeto_test = string.ascii_letters + string.digits + " !?"
    consonanti = set("bcdfghjklmnpqrstvwxyz")
    for _ in range(15):
        testo = "".join(random.choice(alfabeto_test) for _ in range(random.randint(0, 40)))
        atteso = sum(1 for c in testo.lower() if c in consonanti)
        assert esercizi.conta_consonanti(testo) == atteso


# ==============================================================================
# INDICATORE 3: Liste parallele (Peso 6 -> max 30 pt)
# ==============================================================================

def test_prodotto_piu_economico_base():
    controlla_implementata(esercizi.prodotto_piu_economico)
    nomi = ["Pane", "Latte", "Miele", "Uova"]
    prezzi = [2.5, 1.8, 6.0, 3.2]
    assert esercizi.prodotto_piu_economico(nomi, prezzi) == "Latte"
    assert esercizi.prodotto_piu_economico([], []) is None


def test_prodotto_piu_economico_random():
    controlla_implementata(esercizi.prodotto_piu_economico)
    for _ in range(15):
        n = random.randint(1, 12)
        nomi = [f"Prod_{i}" for i in range(n)]
        prezzi = [round(random.uniform(0.5, 100.0), 2) for _ in range(n)]
        atteso = nomi[prezzi.index(min(prezzi))]
        assert esercizi.prodotto_piu_economico(nomi.copy(), prezzi.copy()) == atteso


def test_filtra_sotto_scorta_base():
    controlla_implementata(esercizi.filtra_sotto_scorta)
    nomi = ["Mele", "Pere", "Banane", "Kiwi"]
    quantita = [10, 3, 15, 2]
    assert esercizi.filtra_sotto_scorta(nomi, quantita, 5) == ["Pere", "Kiwi"]
    assert esercizi.filtra_sotto_scorta(nomi, quantita, 1) == []
    assert esercizi.filtra_sotto_scorta([], [], 5) == []


def test_filtra_sotto_scorta_random():
    controlla_implementata(esercizi.filtra_sotto_scorta)
    for _ in range(15):
        n = random.randint(0, 15)
        nomi = [f"Art_{i}" for i in range(n)]
        quantita = [random.randint(0, 30) for _ in range(n)]
        soglia = random.randint(0, 30)
        atteso = [nomi[i] for i in range(n) if quantita[i] < soglia]
        assert esercizi.filtra_sotto_scorta(nomi.copy(), quantita.copy(), soglia) == atteso


def test_calcola_incasso_scontato_base():
    controlla_implementata(esercizi.calcola_incasso_scontato)
    prezzi = [10.0, 20.0, 5.0]
    quantita = [2, 1, 4]
    # Totale lordo = 20 + 20 + 20 = 60.0 -> sconto 10% = 54.0
    assert esercizi.calcola_incasso_scontato(prezzi, quantita, 10) == pytest.approx(54.0)
    assert esercizi.calcola_incasso_scontato([], [], 20) == pytest.approx(0.0)


def test_calcola_incasso_scontato_random():
    controlla_implementata(esercizi.calcola_incasso_scontato)
    for _ in range(15):
        n = random.randint(0, 12)
        prezzi = [round(random.uniform(1.0, 50.0), 2) for _ in range(n)]
        quantita = [random.randint(1, 10) for _ in range(n)]
        sconto = random.randint(0, 50)
        lordo = sum(p * q for p, q in zip(prezzi, quantita))
        atteso = lordo * (1 - sconto / 100)
        assert esercizi.calcola_incasso_scontato(prezzi.copy(), quantita.copy(), sconto) == pytest.approx(atteso, rel=1e-4)


# ==============================================================================
# INDICATORE 4: Gestione File (Peso 5 -> max 25 pt)
# ==============================================================================

def test_salva_dati_separati_base(tmp_path):
    controlla_implementata(esercizi.salva_dati_separati)
    percorso = str(tmp_path / "out_base.txt")
    esercizi.salva_dati_separati(percorso, ["Mario", "Anna", "Luca"], ";")
    assert os.path.exists(percorso), "Il file non è stato creato."
    with open(percorso, "r", encoding="utf-8") as f:
        contenuto = f.read().strip()
    assert contenuto == "Mario;Anna;Luca"


def test_salva_dati_separati_random(tmp_path):
    controlla_implementata(esercizi.salva_dati_separati)
    for i in range(5):
        percorso = str(tmp_path / f"out_rand_{i}.txt")
        elementi = ["".join(random.choices(string.ascii_lowercase, k=5)) for _ in range(random.randint(1, 8))]
        sep = random.choice([",", ";", "|", "-"])
        esercizi.salva_dati_separati(percorso, elementi, sep)
        assert os.path.exists(percorso)
        with open(percorso, "r", encoding="utf-8") as f:
            contenuto = f.read().strip()
        assert contenuto == sep.join(elementi)


def test_leggi_interi_da_file_base(tmp_path):
    controlla_implementata(esercizi.leggi_interi_da_file)
    percorso = str(tmp_path / "numeri_base.txt")
    with open(percorso, "w", encoding="utf-8") as f:
        f.write("10\n-5\n\n42\n0\n")
    assert esercizi.leggi_interi_da_file(percorso) == [10, -5, 42, 0]


def test_leggi_interi_da_file_random(tmp_path):
    controlla_implementata(esercizi.leggi_interi_da_file)
    for i in range(5):
        percorso = str(tmp_path / f"numeri_rand_{i}.txt")
        numeri = [random.randint(-200, 200) for _ in range(random.randint(1, 15))]
        with open(percorso, "w", encoding="utf-8") as f:
            f.write("\n".join(str(n) for n in numeri) + "\n")
        assert esercizi.leggi_interi_da_file(percorso) == numeri


# ==============================================================================
# INDICATORE 5: Qualità e vincoli (Peso 2 -> max 10 pt)
# ==============================================================================

def test_divieto_funzioni_builtin():
    """Verifica che non siano usate le funzioni vietate (min, max, sum, sorted)."""
    with open(esercizi.__file__, "r", encoding="utf-8") as f:
        albero = ast.parse(f.read())

    trovate = []
    for nodo in ast.walk(albero):
        if isinstance(nodo, ast.Call) and isinstance(nodo.func, ast.Name):
            if nodo.func.id in BUILTIN_VIETATE:
                trovate.append(nodo.func.id)

    assert not trovate, f"Usate funzioni vietate: {', '.join(sorted(set(trovate)))}"


def test_presenza_docstring():
    """Verifica che tutte le 12 funzioni mantengano una docstring non vuota."""
    funzioni = _ottieni_funzioni_esercizi()
    mancanti = [f.name for f in funzioni if not ast.get_docstring(f)]
    assert not mancanti, f"Docstring mancante in: {', '.join(mancanti)}"


def test_presenza_commenti():
    """Verifica che ci siano almeno 2 commenti significativi per ciascuna funzione."""
    with open(esercizi.__file__, "r", encoding="utf-8") as f:
        righe = f.readlines()

    funzioni = _ottieni_funzioni_esercizi()
    insufficienti = []

    for func in funzioni:
        inizio = func.lineno - 1
        fine = func.end_lineno
        commenti = 0
        for riga in righe[inizio:fine]:
            testo = riga.strip()
            if "#" in testo:
                parte_commento = testo.split("#", 1)[1].strip()
                if parte_commento and not parte_commento.upper().startswith("TODO"):
                    commenti += 1
        if commenti < 2:
            insufficienti.append(f"{func.name} ({commenti}/2)")

    assert not insufficienti, f"Meno di 2 commenti in: {', '.join(insufficienti)}"
