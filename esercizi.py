def indice_minimo(numeri: list[int]) -> int | None:
    """
    Restituisce l'indice (posizione) del valore minimo presente nella lista
    senza usare min(), sorted() o .index().
    A parità di valore minimo, restituisce il primo indice incontrato.
    Se la lista è vuota, restituisce None.
    """
    # TODO: Scrivi qui il tuo codice
    pass


def conta_maggiori_di(numeri: list[int | float], soglia: int | float) -> int:
    """
    Restituisce quanti elementi della lista sono strettamente maggiori di 'soglia'.
    Se la lista è vuota, restituisce 0.
    """
    # TODO: Scrivi qui il tuo codice
    pass


def calcola_differenza_estremi(numeri: list[int | float]) -> int | float:
    """
    Restituisce la differenza tra il valore massimo e il valore minimo della lista
    (massimo - minimo) senza usare min(), max() o sorted().
    Se la lista è vuota o contiene un solo elemento, restituisce 0.
    """
    # TODO: Scrivi qui il tuo codice
    pass


def sostituisci_prima_occorrenza(lista: list, vecchio, nuovo) -> list:
    """
    Restituisce una lista in cui la prima occorrenza di 'vecchio'
    viene sostituita con 'nuovo'.
    Se 'vecchio' non è presente, restituisce la lista senza modificarla.
    """
    # TODO: Scrivi qui il tuo codice
    pass


def rimuovi_a_indice(lista: list, indice: int) -> list:
    """
    Restituisce una lista ottenuta rimuovendo l'elemento alla posizione 'indice'.
    Se 'indice' non è valido (negativo o >= lunghezza della lista),
    restituisce la lista senza modificarla.
    """
    # TODO: Scrivi qui il tuo codice
    pass


def somma_dispari_positivi(numeri: list[int]) -> int:
    """
    Restituisce la somma dei soli numeri che sono contemporaneamente
    dispari e strettamente maggiori di zero (> 0).
    Se non ci sono numeri con queste caratteristiche o la lista è vuota, restituisce 0.
    """
    # TODO: Scrivi qui il tuo codice
    pass


def conta_consonanti(testo: str) -> int:
    """
    Restituisce il numero di consonanti dell'alfabeto inglese presenti nella stringa,
    ignorando maiuscole/minuscole, vocali (a, e, i, o, u), spazi, numeri e simboli.
    """
    # TODO: Scrivi qui il tuo codice
    pass


def prodotto_piu_economico(prodotti: list[str], prezzi: list[float]) -> str | None:
    """
    Date due liste parallele (nomi dei prodotti e rispettivi prezzi),
    restituisce il nome del prodotto con il prezzo più basso senza usare min().
    A parità di prezzo minimo, restituisce il primo incontrato.
    Se le liste sono vuote o hanno lunghezza diversa, restituisce None.
    """
    # TODO: Scrivi qui il tuo codice
    pass


def filtra_sotto_scorta(prodotti: list[str], giacenze: list[int], soglia: int) -> list[str]:
    """
    Date due liste parallele (nomi dei prodotti e rispettive quantità in magazzino),
    restituisce una lista con i nomi dei prodotti la cui giacenza è strettamente
    inferiore a 'soglia' (< soglia).
    Se le liste sono vuote o hanno lunghezza diversa, restituisce [].
    """
    # TODO: Scrivi qui il tuo codice
    pass


def calcola_incasso_scontato(prezzi: list[float], quantita: list[int], sconto_perc: float) -> float:
    """
    Date due liste parallele (prezzo unitario e quantità venduta di ogni articolo),
    calcola l'incasso totale e applica lo sconto percentuale 'sconto_perc'
    (es. sconto_perc=10 significa sconto del 10%, quindi totale * 0.90) senza usare sum().
    Se le liste sono vuote o hanno lunghezza diversa, restituisce 0.0.
    """
    # TODO: Scrivi qui il tuo codice
    pass


def salva_dati_separati(percorso_file: str, elementi: list) -> None:
    """
    Scrive nel file indicato da 'percorso_file' tutti gli elementi della lista
    separati da punto e virgola ';' (es. "Nord;Centro;Sud" oppure "12;45;8").
    Se la lista è vuota, crea comunque un file vuoto.
    """
    # TODO: Scrivi qui il tuo codice
    pass


def leggi_interi_da_file(percorso_file: str) -> list[int]:
    """
    Legge il contenuto del file indicato da 'percorso_file' (numeri interi separati
    da punto e virgola ';', anche su una sola riga) e restituisce una lista di int.
    Se il file è vuoto, restituisce [].
    """
    # TODO: Scrivi qui il tuo codice
    pass
