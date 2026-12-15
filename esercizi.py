def trova_minimo(numeri: list[int]) -> int | None:
    """
    Restituisce il valore minimo presente nella lista senza usare min() o sorted().
    Se la lista è vuota, restituisce None.
    """
    # TODO: Scrivi qui il tuo codice
    pass


def trova_massimo(numeri: list[int]) -> int | None:
    """
    Restituisce il valore massimo presente nella lista senza usare max() o sorted().
    Se la lista è vuota, restituisce None.
    """
    # TODO: Scrivi qui il tuo codice
    pass


def calcola_media(numeri: list[int | float]) -> float:
    """
    Restituisce la media aritmetica dei valori nella lista senza usare sum().
    Se la lista è vuota, restituisce 0.0.
    """
    # TODO: Scrivi qui il tuo codice
    pass


def elimina_elemento(lista: list, valore) -> list:
    """
    Restituisce una lista contenente tutti gli elementi di 'lista'
    tranne la prima occorrenza di 'valore'.
    Se 'valore' non è presente, restituisce la lista senza modificarla.
    """
    # TODO: Scrivi qui il tuo codice
    pass


def inserisci_elemento(lista: list, indice: int, valore) -> list:
    """
    Restituisce una lista in cui 'valore' è inserito alla posizione 'indice'.
    """
    # TODO: Scrivi qui il tuo codice
    pass


def somma_pari(numeri: list[int]) -> int:
    """
    Restituisce la somma dei soli numeri pari presenti nella lista.
    Se non ci sono numeri pari o la lista è vuota, restituisce 0.
    """
    # TODO: Scrivi qui il tuo codice
    pass


def conta_vocali(testo: str) -> int:
    """
    Restituisce il numero di vocali (a, e, i, o, u) presenti nella stringa,
    ignorando la differenza tra maiuscole e minuscole.
    """
    # TODO: Scrivi qui il tuo codice
    pass


def studente_migliore(nomi: list[str], voti: list[int | float]) -> str | None:
    """
    Date due liste parallele (nomi degli studenti e rispettivi voti),
    restituisce il nome dello studente con il voto più alto senza usare max().
    A parità di voto massimo, restituisce il primo incontrato.
    Se le liste sono vuote o hanno lunghezza diversa, restituisce None.
    """
    # TODO: Scrivi qui il tuo codice
    pass


def filtra_sufficienze(nomi: list[str], voti: list[int | float]) -> list[str]:
    """
    Date due liste parallele (nomi degli studenti e rispettivi voti),
    restituisce una lista contenente i nomi degli studenti con voto >= 6.
    Se le liste sono vuote o hanno lunghezza diversa, restituisce [].
    """
    # TODO: Scrivi qui il tuo codice
    pass


def calcola_spesa_totale(prezzi: list[float], quantita: list[int]) -> float:
    """
    Date due liste parallele (prezzo unitario e quantità acquistata di ogni prodotto),
    restituisce la spesa totale complessiva senza usare sum().
    Se le liste sono vuote o hanno lunghezza diversa, restituisce 0.0.
    """
    # TODO: Scrivi qui il tuo codice
    pass


def scrivi_lista_su_file(percorso_file: str, elementi: list) -> None:
    """
    Scrive nel file indicato da 'percorso_file' tutti gli elementi della lista
    separati da una virgola (es. "mela,pera,banana" oppure "10,20,30").
    Se la lista è vuota, crea comunque un file vuoto.
    """
    # TODO: Scrivi qui il tuo codice
    pass


def leggi_lista_da_file(percorso_file: str) -> list[str]:
    """
    Legge il contenuto del file indicato da 'percorso_file' (valori separati da virgola,
    anche su una sola riga) e restituisce una lista di stringhe pulite da eventuali
    spazi o ritorni a capo. Se il file è vuoto, restituisce [].
    """
    # TODO: Scrivi qui il tuo codice
    pass
