import ast
import math
import random
import tokenize
import esercizi
from esercizi import (
    trova_minimo,
    trova_massimo,
    calcola_media,
    elimina_elemento,
    inserisci_elemento,
    somma_pari,
    conta_vocali,
    studente_migliore,
    filtra_sufficienze,
    calcola_spesa_totale,
    scrivi_lista_su_file,
    leggi_lista_da_file,
)

# --- 1. Test trova_minimo ---
def test_trova_minimo_base():
    assert trova_minimo([10, 3, 25, -4, 8]) == -4
    assert trova_minimo([7]) == 7
    assert trova_minimo([]) is None

def test_trova_minimo_random():
    for _ in range(5):
        dati = [random.randint(-100, 100) for _ in range(12)]
        assert trova_minimo(dati) == min(dati)


# --- 2. Test trova_massimo ---
def test_trova_massimo_base():
    assert trova_massimo([10, 3, 25, -4, 8]) == 25
    assert trova_massimo([-10, -3, -25]) == -3
    assert trova_massimo([]) is None

def test_trova_massimo_random():
    for _ in range(5):
        dati = [random.randint(-100, 100) for _ in range(12)]
        assert trova_massimo(dati) == max(dati)


# --- 3. Test calcola_media ---
def test_calcola_media_base():
    assert math.isclose(calcola_media([4, 6, 8, 10]), 7.0)
    assert math.isclose(calcola_media([5, 6]), 5.5)
    assert calcola_media([]) == 0.0

def test_calcola_media_random():
    for _ in range(5):
        dati = [random.randint(1, 50) for _ in range(10)]
        assert math.isclose(calcola_media(dati), sum(dati) / len(dati))


# --- 4. Test elimina_elemento ---
def test_elimina_elemento_base():
    assert elimina_elemento([10, 20, 30, 20], 20) == [10, 30, 20]
    assert elimina_elemento([10, 20, 30], 99) == [10, 20, 30]
    assert elimina_elemento([], 10) == []

def test_elimina_elemento_random():
    for _ in range(5):
        dati = [random.randint(1, 10) for _ in range(8)]
        target = random.choice(dati)
        atteso = list(dati)
        atteso.remove(target)
        assert elimina_elemento(list(dati), target) == atteso


# --- 5. Test inserisci_elemento ---
def test_inserisci_elemento_base():
    assert inserisci_elemento([10, 20, 30], 1, 99) == [10, 99, 20, 30]
    assert inserisci_elemento([10, 20], 0, 5) == [5, 10, 20]
    assert inserisci_elemento([10, 20], 10, 30) == [10, 20, 30]
    assert inserisci_elemento([], 0, 42) == [42]

def test_inserisci_elemento_random():
    for _ in range(5):
        dati = [random.randint(1, 50) for _ in range(8)]
        idx = random.randint(0, len(dati))
        val = 999
        atteso = list(dati)
        atteso.insert(idx, val)
        assert inserisci_elemento(list(dati), idx, val) == atteso


# --- 6. Test somma_pari ---
def test_somma_pari_base():
    assert somma_pari([1, 2, 3, 4, 5, 6]) == 12
    assert somma_pari([1, 3, 5, 7]) == 0
    assert somma_pari([]) == 0
    assert somma_pari([-2, -3, 4]) == 2

def test_somma_pari_random():
    for _ in range(5):
        dati = [random.randint(-50, 50) for _ in range(15)]
        assert somma_pari(dati) == sum(x for x in dati if x % 2 == 0)


# --- 7. Test conta_vocali ---
def test_conta_vocali_base():
    assert conta_vocali("informatica") == 5
    assert conta_vocali("AEIOU") == 5
    assert conta_vocali("bcdfg") == 0

def test_conta_vocali_random():
    alfabeto = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ "
    for _ in range(5):
        testo = "".join(random.choices(alfabeto, k=20))
        assert conta_vocali(testo) == sum(1 for c in testo.lower() if c in "aeiou")


# --- 8. Test studente_migliore (Liste parallele) ---
def test_studente_migliore_base():
    assert studente_migliore(["Anna", "Luca", "Marco"], [7, 9, 8]) == "Luca"
    assert studente_migliore(["Anna", "Luca", "Marco"], [8, 8, 6]) == "Anna"
    assert studente_migliore([], []) is None
    assert studente_migliore(["Anna"], [7, 8]) is None

def test_studente_migliore_random():
    nomi_pool = ["Sofia", "Leonardo", "Giulia", "Francesco", "Aurora", "Alessandro"]
    for _ in range(5):
        nomi = random.sample(nomi_pool, 4)
        voti = [random.randint(3, 10) for _ in range(4)]
        atteso = nomi[voti.index(max(voti))]
        assert studente_migliore(nomi, voti) == atteso


# --- 9. Test filtra_sufficienze (Liste parallele) ---
def test_filtra_sufficienze_base():
    assert filtra_sufficienze(["Anna", "Luca", "Marco", "Sara"], [5, 6, 8, 4]) == ["Luca", "Marco"]
    assert filtra_sufficienze(["Anna", "Luca"], [4, 5]) == []
    assert filtra_sufficienze([], []) == []
    assert filtra_sufficienze(["Anna"], [6, 7]) == []

def test_filtra_sufficienze_random():
    nomi_pool = ["Sofia", "Leonardo", "Giulia", "Francesco", "Aurora", "Alessandro"]
    for _ in range(5):
        nomi = random.sample(nomi_pool, 5)
        voti = [random.randint(3, 10) for _ in range(5)]
        atteso = [n for n, v in zip(nomi, voti) if v >= 6]
        assert filtra_sufficienze(nomi, voti) == atteso


# --- 10. Test calcola_spesa_totale (Liste parallele) ---
def test_calcola_spesa_totale_base():
    assert math.isclose(calcola_spesa_totale([2.5, 10.0, 1.2], [2, 1, 5]), 21.0)
    assert calcola_spesa_totale([], []) == 0.0
    assert calcola_spesa_totale([5.0], [1, 2]) == 0.0

def test_calcola_spesa_totale_random():
    for _ in range(5):
        prezzi = [round(random.uniform(1.0, 20.0), 2) for _ in range(5)]
        quantita = [random.randint(1, 6) for _ in range(5)]
        atteso = sum(p * q for p, q in zip(prezzi, quantita))
        assert math.isclose(calcola_spesa_totale(prezzi, quantita), atteso)


# --- 11. Test scrivi_lista_su_file ---
def test_scrivi_lista_su_file_base(tmp_path):
    file_test = tmp_path / "uscita.txt"
    scrivi_lista_su_file(str(file_test), ["mela", "pera", "banana"])
    assert file_test.read_text(encoding="utf-8").strip() == "mela,pera,banana"

    file_vuoto = tmp_path / "vuoto.txt"
    scrivi_lista_su_file(str(file_vuoto), [])
    assert file_vuoto.exists()
    assert file_vuoto.read_text(encoding="utf-8") == ""

def test_scrivi_lista_su_file_random(tmp_path):
    for i in range(5):
        file_rnd = tmp_path / f"test_{i}.txt"
        dati = [random.randint(1, 100) for _ in range(8)]
        scrivi_lista_su_file(str(file_rnd), dati)
        atteso = ",".join(str(x) for x in dati)
        assert file_rnd.read_text(encoding="utf-8").strip() == atteso


# --- 12. Test leggi_lista_da_file ---
def test_leggi_lista_da_file_base(tmp_path):
    file_test = tmp_path / "ingresso.txt"
    file_test.write_text("rosso,verde,blu\n", encoding="utf-8")
    assert leggi_lista_da_file(str(file_test)) == ["rosso", "verde", "blu"]

    file_vuoto = tmp_path / "vuoto.txt"
    file_vuoto.write_text("", encoding="utf-8")
    assert leggi_lista_da_file(str(file_vuoto)) == []

def test_leggi_lista_da_file_random(tmp_path):
    parole = ["alpha", "beta", "gamma", "delta", "epsilon", "zeta"]
    for i in range(5):
        file_rnd = tmp_path / f"read_{i}.txt"
        scelte = [random.choice(parole) for _ in range(6)]
        file_rnd.write_text(",".join(scelte), encoding="utf-8")
        assert leggi_lista_da_file(str(file_rnd)) == scelte


# --- Controllo presenza Docstring su tutte le 12 funzioni ---
def test_presenza_docstring():
    funzioni = (
        esercizi.trova_minimo,
        esercizi.trova_massimo,
        esercizi.calcola_media,
        esercizi.elimina_elemento,
        esercizi.inserisci_elemento,
        esercizi.somma_pari,
        esercizi.conta_vocali,
        esercizi.studente_migliore,
        esercizi.filtra_sufficienze,
        esercizi.calcola_spesa_totale,
        esercizi.scrivi_lista_su_file,
        esercizi.leggi_lista_da_file,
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


# --- Controllo presenza commenti (#) ---
def test_presenza_commenti():
    commenti = []
    with open("esercizi.py", "rb") as f:
        tokens = tokenize.tokenize(f.readline)
        for token in tokens:
            if token.type == tokenize.COMMENT:
                if not token.string.startswith("# TODO"):
                    commenti.append(token.string)

    assert len(commenti) >= 6, "Devi inserire almeno 6 commenti per spiegare i passaggi del tuo codice!"
