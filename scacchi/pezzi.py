# pezzi.py

class Pezzo:
    def __init__(self, colore):
        self.colore = colore  # "bianco" o "nero"

    def mossa_valida(self, inizio, fine, scacchiera):
        """Metodo base che verrà sovrascritto da ogni pezzo."""
        raise NotImplementedError("Ogni pezzo deve implementare le proprie regole di mossa.")

    def _percorso_libero_ortogonale(self, inizio, fine, scacchiera):
        """Funzione di supporto per verificare se la strada è libera in linea retta."""
        r_ini, c_ini = inizio
        r_fin, c_fin = fine
        
        passo_r = 0 if r_ini == r_fin else (1 if r_fin > r_ini else -1)
        passo_c = 0 if c_ini == c_fin else (1 if c_fin > c_ini else -1)
        
        curr_r, curr_c = r_ini + passo_r, c_ini + passo_c
        while (curr_r, curr_c) != (r_fin, c_fin):
            if scacchiera[curr_r][curr_c] is not None:
                return False
            curr_r += passo_r
            curr_c += passo_c
        return True

    def _percorso_libero_diagonale(self, inizio, fine, scacchiera):
        """Funzione di supporto per verificare se la strada è libera in diagonale."""
        r_ini, c_ini = inizio
        r_fin, c_fin = fine
        
        passo_r = 1 if r_fin > r_ini else -1
        passo_c = 1 if c_fin > c_ini else -1
        
        curr_r, curr_c = r_ini + passo_r, c_ini + passo_c
        while (curr_r, curr_c) != (r_fin, c_fin):
            if scacchiera[curr_r][curr_c] is not None:
                return False
            curr_r += passo_r
            curr_c += passo_c
        return True

    def __str__(self):
        # Ritorna direttamente il simbolo Unicode corrispondente al pezzo/colore
        return self.keycode


class Pedone(Pezzo):
    def __init__(self, colore):
        super().__init__(colore)
        self.simbolo = "P"
        self.keycode = "♙" if self.colore == "bianco" else "♟"

    def mossa_valida(self, inizio, fine, scacchiera):
        r_ini, c_ini = inizio
        r_fin, c_fin = fine
        destinazione = scacchiera[r_fin][c_fin]
        
        # Determina la direzione del movimento in base al colore
        direzione = -1 if self.colore == "bianco" else 1
        riga_iniziale = 6 if self.colore == "bianco" else 1

        # Avanzamento di 1 casella (dritto)
        if c_ini == c_fin and r_fin == r_ini + direzione:
            return destinazione is None

        # Avanzamento iniziale di 2 caselle
        if c_ini == c_fin and r_ini == riga_iniziale and r_fin == r_ini + (2 * direzione):
            casella_intermedia = scacchiera[r_ini + direzione][c_ini]
            return destinazione is None and casella_intermedia is None

        # Cattura in diagonale di 1 casella
        if abs(c_fin - c_ini) == 1 and r_fin == r_ini + direzione:
            return destinazione is not None and destinazione.colore != self.colore

        return False


class Torre(Pezzo):
    def __init__(self, colore):
        super().__init__(colore)
        self.simbolo = "T"
        self.keycode = "♖" if self.colore == "bianco" else "♜"

    def mossa_valida(self, inizio, fine, scacchiera):
        r_ini, c_ini = inizio
        r_fin, c_fin = fine
        
        # Movimento solo ortogonale
        if r_ini == r_fin or c_ini == c_fin:
            return self._percorso_libero_ortogonale(inizio, fine, scacchiera)
        return False


class Cavallo(Pezzo):
    def __init__(self, colore):
        super().__init__(colore)
        self.simbolo = "C"
        self.keycode = "♘" if self.colore == "bianco" else "♞"

    def mossa_valida(self, inizio, fine, scacchiera):
        r_ini, c_ini = inizio
        r_fin, c_fin = fine
        
        diff_r = abs(r_fin - r_ini)
        diff_c = abs(c_fin - c_ini)
        
        # Movimento a L (non serve controllare se il percorso è libero, salta!)
        return (diff_r == 2 and diff_c == 1) or (diff_r == 1 and diff_c == 2)


class Alfiere(Pezzo):
    def __init__(self, colore):
        super().__init__(colore)
        self.simbolo = "A"
        self.keycode = "♗" if self.colore == "bianco" else "♝"

    def mossa_valida(self, inizio, fine, scacchiera):
        r_ini, c_ini = inizio
        r_fin, c_fin = fine
        
        # Movimento solo diagonale (le variazioni di riga e colonna devono essere uguali)
        if abs(r_fin - r_ini) == abs(c_fin - c_ini):
            return self._percorso_libero_diagonale(inizio, fine, scacchiera)
        return False


class Donna(Pezzo):
    def __init__(self, colore):
        super().__init__(colore)
        self.simbolo = "D"
        self.keycode = "♕" if self.colore == "bianco" else "♛"

    def mossa_valida(self, inizio, fine, scacchiera):
        r_ini, c_ini = inizio
        r_fin, c_fin = fine
        
        # Combina i movimenti di Torre (ortogonale) e Alfiere (diagonale)
        if r_ini == r_fin or c_ini == c_fin:
            return self._percorso_libero_ortogonale(inizio, fine, scacchiera)
        elif abs(r_fin - r_ini) == abs(c_fin - c_ini):
            return self._percorso_libero_diagonale(inizio, fine, scacchiera)
        return False


class Re(Pezzo):
    def __init__(self, colore):
        super().__init__(colore)
        self.simbolo = "R"
        self.keycode = "♔" if self.colore == "bianco" else "♚"

    def mossa_valida(self, inizio, fine, scacchiera):
        r_ini, c_ini = inizio
        r_fin, c_fin = fine
        
        # Può muoversi di una sola casella in qualsiasi direzione
        return abs(r_fin - r_ini) <= 1 and abs(c_fin - c_ini) <= 1