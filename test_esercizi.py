import ast
import math
import random
import tokenize
import esercizi
from esercizi import (
    indice_minimo,
    conta_maggiori_di,
    calcola_differenza_estremi,
    sostituisci_prima_occorrenza,
    rimuovi_a_indice,
    somma_dispari_positivi,
    conta_consonanti,
    prodotto_piu_economico,
    filtra_sotto_scorta,
    calcola_incasso_scontato,
    salva_dati_separati,
    leggi_interi_da_file,
)

# --- 1. Test indice_minimo ---
def test_indice_minimo_base():
    assert indice_minimo([10, 3, 25, -4, 8]) == 3
    assert indice_minimo([5, 2, 2, 9]) == 1
    assert indice_minimo([7]) == 0
    assert indice_minimo([]) is None

def test_indice_minimo_random():
    for _ in range(5):
        dati = [random.randint(-100, 100) for _ in range(12)]
        assert indice_minimo(dati) == dati.index(min(dati))


# --- 2. Test conta_maggiori_di ---
def test_conta_maggiori_di_base():
    assert conta_maggiori_di([4, 10, 6, 12, 6], 6) == 2
    assert conta_maggiori_di([1, 2, 3], 10) == 0
    assert conta_maggiori_di([], 5) == 0

def test_conta_maggiori_di_random():
    for _ in range(5):
        dati = [random.randint(-20, 50) for _ in range(15)]
        soglia = random.randint(-10, 40)
        assert conta_maggiori_di(dati, soglia) == sum(1 for x in dati if x > soglia)


# --- 3. Test calcola_differenza_estremi ---
def test_calcola_differenza_estremi_base():
    assert calcola_differenza_estremi([10, 3, 25, 8]) == 22
    assert calcola_differenza_estremi([-10, -2, -5]) == 8
    assert calcola_differenza_estremi([42]) == 0
    assert calcola_differenza_estremi([]) == 0

def test_calcola_differenza_estremi_random():
    for _ in range(5):
        dati = [random.randint(-100, 100) for _ in range(10)]
        assert calcola_differenza_estremi(dati) == (max(dati) - min(dati))


# --- 4. Test sostituisci_prima_occorrenza ---
def test_sostituisci_prima_occorrenza_base():
    assert sostituisci_prima_occorrenza([10, 20, 30, 20], 20, 99) == [10, 99, 30, 20]
    assert sostituisci_prima_occorrenza([10, 20, 30], 50, 99) == [10, 20, 30]
    assert sostituisci_prima_occorrenza([], 10, 20) == []

def test_sostituisci_prima_occorrenza_random():
    for _ in range(5):
        dati = [random.randint(1, 8) for _ in range(8)]
        target = random.choice(dati)
        atteso = list(dati)
        atteso[atteso.index(target)] = 999
        assert sostituisci_prima_occorrenza(list(dati), target, 999) == atteso


# --- 5. Test rimuovi_a_indice ---
def test_rimuovi_a_indice_base():
    assert rimuovi_a_indice([10, 20, 30, 40], 1) == [10, 30, 40]
    assert rimuovi_a_indice([10, 20], 0) == [20]
    assert rimuovi_a_indice([10, 20], 5) == [10, 20]
    assert rimuovi_a_indice([10, 20], -1) == [10, 20]
    assert rimuovi_a_indice([], 0) == []

def test_rimuovi_a_indice_random():
    for _ in range(5):
        dati = [random.randint(1, 50) for _ in range(8)]
        idx = random.randint(0, len(dati) - 1)
        atteso = list(dati)
        atteso.pop(idx)
        assert rimuovi_a_indice(list(dati), idx) == atteso


# --- 6. Test somma_dispari_positivi ---
def test_somma_dispari_positivi_base():
    assert somma_dispari_positivi([1, 2, 3, 4, 5]) == 9
    assert somma_dispari_positivi([-5, -3, 0, 2, 4]) == 0
    assert somma_dispari_positivi([-7, 3, -1, 5]) == 8
    assert somma_dispari_positivi([]) == 0

def test_somma_dispari_positivi_random():
    for _ in range(5):
        dati = [random.randint(-50, 50) for _ in range(15)]
        assert somma_dispari_positivi(dati) == sum(x for x in dati if x > 0 and x % 2 != 0)


# --- 7. Test conta_consonanti ---
def test_conta_consonanti_base():
    assert conta_consonanti("Python 3.12!") == 5
    assert conta_consonanti("AEIOU aeiou 123") == 0
    assert conta_consonanti("Scuola") == 3

def test_conta_consonanti_random():
    caratteri = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 !?"
    consonanti = set("bcdfghjklmnpqrstvwxyz")
    for _ in range(5):
        testo = "".join(random.choices(caratteri, k=25))
        atteso = sum(1 for c in testo.lower() if c in consonanti)
        assert conta_consonanti(testo) == atteso


# --- 8. Test prodotto_piu_economico (Liste parallele) ---
def test_prodotto_piu_economico_base():
    assert prodotto_piu_economico(["Mouse", "Tastiera", "Cavo"], [19.9, 45.0, 8.5]) == "Cavo"
    assert prodotto_piu_economico(["Penna", "Matita", "Gomma"], [1.5, 1.5, 2.0]) == "Penna"
    assert prodotto_piu_economico([], []) is None
    assert prodotto_piu_economico(["Mouse"], [10.0, 20.0]) is None

def test_prodotto_piu_economico_random():
    pool = ["Monitor", "Webcam", "Cuffie", "SSD", "Hub USB", "Microfono"]
    for _ in range(5):
        prodotti = random.sample(pool, 4)
        prezzi = [round(random.uniform(5.0, 150.0), 2) for _ in range(4)]
        atteso = prodotti[prezzi.index(min(prezzi))]
        assert prodotto_piu_economico(prodotti, prezzi) == atteso


# --- 9. Test filtra_sotto_scorta (Liste parallele) ---
def test_filtra_sotto_scorta_base():
    assert filtra_sotto_scorta(["Vite", "Bullone", "Dado", "Rondella"], [3, 15, 5, 2], 5) == ["Vite", "Rondella"]
    assert filtra_sotto_scorta(["Vite", "Dado"], [10, 20], 5) == []
    assert filtra_sotto_scorta([], [], 5) == []
    assert filtra_sotto_scorta(["Vite"], [2, 3], 5) == []

def test_filtra_sotto_scorta_random():
    pool = ["Monitor", "Webcam", "Cuffie", "SSD", "Hub USB", "Microfono"]
    for _ in range(5):
        prodotti = random.sample(pool, 5)
        giacenze = [random.randint(0, 20) for _ in range(5)]
        soglia = random.randint(4, 15)
        atteso = [p for p, g in zip(prodotti, giacenze) if g < soglia]
        assert filtra_sotto_scorta(prodotti, giacenze, soglia) == atteso


# --- 10. Test calcola_incasso_scontato (Liste parallele) ---
def test_calcola_incasso_scontato_base():
    assert math.isclose(calcola_incasso_scontato([10.0, 20.0], [2, 3], 10.0), 72.0)
    assert math.isclose(calcola_incasso_scontato([5.0, 15.0], [2, 2], 0.0), 40.0)
    assert calcola_incasso_scontato([], [], 20.0) == 0.0
    assert calcola_incasso_scontato([10.0], [1, 2], 10.0) == 0.0

def test_calcola_incasso_scontato_random():
    for _ in range(5):
        prezzi = [round(random.uniform(2.0, 30.0), 2) for _ in range(5)]
        quantita = [random.randint(1, 5) for _ in range(5)]
        sconto = random.choice([5.0, 10.0, 15.0, 20.0, 25.0])
        lordo = sum(p * q for p, q in zip(prezzi, quantita))
        atteso = lordo * (1.0 - sconto / 100.0)
        assert math.isclose(calcola_incasso_scontato(prezzi, quantita, sconto), atteso)


# --- 11. Test salva_dati_separati ---
def test_salva_dati_separati_base(tmp_path):
    file_test = tmp_path / "dati.txt"
    salva_dati_separati(str(file_test), ["Nord", "Centro", "Sud"])
    assert file_test.read_text(encoding="utf-8").strip() == "Nord;Centro;Sud"

    file_vuoto = tmp_path / "vuoto.txt"
    salva_dati_separati(str(file_vuoto), [])
    assert file_vuoto.exists()
    assert file_vuoto.read_text(encoding="utf-8") == ""

def test_salva_dati_separati_random(tmp_path):
    for i in range(5):
        file_rnd = tmp_path / f"out_{i}.txt"
        dati = [random.randint(10, 99) for _ in range(7)]
        salva_dati_separati(str(file_rnd), dati)
        atteso = ";".join(str(x) for x in dati)
        assert file_rnd.read_text(encoding="utf-8").strip() == atteso


# --- 12. Test leggi_interi_da_file ---
def test_leggi_interi_da_file_base(tmp_path):
    file_test = tmp_path / "numeri.txt"
    file_test.write_text("15; 28; -4; 100\n", encoding="utf-8")
    assert leggi_interi_da_file(str(file_test)) == [15, 28, -4, 100]

    file_vuoto = tmp_path / "vuoto.txt"
    file_vuoto.write_text("", encoding="utf-8")
    assert leggi_interi_da_file(str(file_vuoto)) == []

def test_leggi_interi_da_file_random(tmp_path):
    for i in range(5):
        file_rnd = tmp_path / f"in_{i}.txt"
        numeri = [random.randint(-50, 200) for _ in range(8)]
        file_rnd.write_text(";".join(str(n) for n in numeri), encoding="utf-8")
        assert leggi_interi_da_file(str(file_rnd)) == numeri


# --- Controllo presenza Docstring su tutte le 12 funzioni ---
def test_presenza_docstring():
    funzioni = (
        esercizi.indice_minimo,
        esercizi.conta_maggiori_di,
        esercizi.calcola_differenza_estremi,
        esercizi.sostituisci_prima_occorrenza,
        esercizi.rimuovi_a_indice,
        esercizi.somma_dispari_positivi,
        esercizi.conta_consonanti,
        esercizi.prodotto_piu_economico,
        esercizi.filtra_sotto_scorta,
        esercizi.calcola_incasso_scontato,
        esercizi.salva_dati_separati,
        esercizi.leggi_interi_da_file,
    )
    for func in funzioni:
        doc = func.__doc__
        assert doc is not None and len(doc.strip()) > 10, (
            f"Manca la docstring o è troppo corta in '{func.__name__}'!"
        )


# --- Controllo divieto funzioni built-in ---
def test_divieto_funzioni_builtin():
    with open("esercizi.py", "r", encoding="utf-8") as f:
        albero = ast.parse(f.read())

    funzioni_vietate = {"max", "min", "sum", "sorted"}

    for nodo in ast.walk(albero):
        if isinstance(nodo, ast.Call) and isinstance(nodo.func, ast.Name):
            assert nodo.func.id not in funzioni_vietate, (
                f"Hai usato la funzione vietata '{nodo.func.id}()'. Devi implementare l'algoritmo manualmente!"
            )


# --- Controllo presenza commenti (#) su ogni funzione ---
def test_presenza_commenti():
    with open("esercizi.py", "r", encoding="utf-8") as f:
        sorgente = f.read()

    albero = ast.parse(sorgente)
    intervalli_funzioni = {}
    for nodo in albero.body:
        if isinstance(nodo, ast.FunctionDef):
            intervalli_funzioni[nodo.name] = (nodo.lineno, nodo.end_lineno)

    commenti_per_funzione = {nome: 0 for nome in intervalli_funzioni}

    with open("esercizi.py", "rb") as f:
        for token in tokenize.tokenize(f.readline):
            if token.type == tokenize.COMMENT:
                testo_commento = token.string.lstrip("#").strip()
                # Ignora i TODO dello scheletro e i commenti vuoti
                if not testo_commento or testo_commento.upper().startswith("TODO"):
                    continue
                riga = token.start[0]
                for nome, (inizio, fine) in intervalli_funzioni.items():
                    if inizio <= riga <= fine:
                        commenti_per_funzione[nome] += 1
                        break

    funzioni_carenti = [
        f"{nome} ({n}/2)" for nome, n in commenti_per_funzione.items() if n < 2
    ]

    assert not funzioni_carenti, (
        "Devi inserire almeno 2 commenti significativi dentro OGNI funzione. "
        f"Mancano commenti in: {', '.join(funzioni_carenti)}"
    )
