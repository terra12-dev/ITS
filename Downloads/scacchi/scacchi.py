class Pezzo:
    def __init__(self, colore):
        self.colore = colore  # "bianco" o "nero"

    def mossa_valida(self, inizio, fine, scacchiera):
        """
        Verifica se il movimento è geometricamente valido per questo pezzo.
        inizio e fine sono tuple (riga, colonna) -> es. (6, 0)
        """
        raise NotImplementedError("Questo metodo va implementato nella sottoclasse del pezzo specifico")

    def __str__(self):
        # Restituisce il simbolo per la stampa a schermo
        return self.simbolo.upper() if self.colore == "bianco" else self.simbolo.lower()

class Torre(Pezzo):
    def __init__(self, colore):
        super().__init__(colore)
        self.simbolo = "T"

    def mossa_valida(self, inizio, fine, scacchiera):
        r_inizio, c_inizio = inizio
        r_fine, c_fine = fine
        
        # La torre si muove solo in linea retta (stessa riga o stessa colonna)
        return r_inizio == r_fine or c_inizio == c_fine


class Cavallo(Pezzo):
    def __init__(self, colore):
        super().__init__(colore)
        self.simbolo = "C"

    def mossa_valida(self, inizio, fine, scacchiera):
        r_inizio, c_inizio = inizio
        r_fine, c_fine = fine
        
        diff_riga = abs(r_fine - r_inizio)
        diff_col = abs(c_fine - c_inizio)
        
        # Il cavallo si muove a L (2 e 1, oppure 1 e 2)
        return (diff_riga == 2 and diff_col == 1) or (diff_riga == 1 and diff_col == 2)


def crea_scacchiera():
    # Preset manuale delle righe principali
    pezzi_neri = ["t", "c", "a", "d", "r", "a", "c", "t"]
    pezzi_bianchi = ["T", "C", "A", "D", "R", "A", "C", "T"]
    
    # Costruzione automatica della matrice 8x8
    scacchiera = [
        pezzi_neri,                           # Riga 0: Pezzi neri
        ["p"] * 8,                            # Riga 1: Pedoni neri
        ["."] * 8,                            # Riga 2: Vuota
        ["."] * 8,                            # Riga 3: Vuota
        ["."] * 8,                            # Riga 4: Vuota
        ["."] * 8,                            # Riga 5: Vuota
        ["P"] * 8,                            # Riga 6: Pedoni bianchi
        pezzi_bianchi                         # Riga 7: Pezzi bianchi
    ]
    return scacchiera

# Genera la scacchiera
scacchiere_gioco = crea_scacchiera()
