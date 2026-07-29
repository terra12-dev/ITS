from pezzi import Pedone, Torre, Cavallo, Alfiere, Donna, Re
import string
import os
import subprocess
string.ascii_uppercase

def crea_scacchiera_iniziale():
    scacchiera = [[None for _ in range(8)] for _ in range(8)]

    # Pezzi Neri (Righe 0 e 1)
    scacchiera[0] = [
        Torre("nero"), Cavallo("nero"), Alfiere("nero"), Donna("nero"),
        Re("nero"), Alfiere("nero"), Cavallo("nero"), Torre("nero")
    ]
    scacchiera[1] = [Pedone("nero") for _ in range(8)]

    # Pezzi Bianchi (Righe 6 e 7)
    scacchiera[6] = [Pedone("bianco") for _ in range(8)]
    scacchiera[7] = [
        Torre("bianco"), Cavallo("bianco"), Alfiere("bianco"), Donna("bianco"),
        Re("bianco"), Alfiere("bianco"), Cavallo("bianco"), Torre("bianco")
    ]

    return scacchiera;

# ==========================================
# 3. LOGICA DI STAMPA A COLORI ANSI
# ==========================================

# Codici di escape ANSI per i colori del terminale
RESET = "\033[0m"

# Sfondi della scacchiera
BG_CHIARO = "\033[48;5;223m"   # Casella chiara (marrone chiaro/beige)
BG_SCURO = "\033[48;5;130m"    # Casella scura (marrone legno)

# Colori del testo per i pezzi
FG_BIANCO = "\033[38;5;15;1m"  # Testo Bianco brillante + Bold
FG_NERO = "\033[38;5;232;1m"   # Testo Nero intenso + Bold


def abilita_colori_windows():
    """Abilita i codici ANSI sul terminale Windows (CMD / PowerShell)."""
    if os.name == 'nt':
        os.system('')


def formatta_casella(riga, colonna, pezzo):
    # Alterna le caselle chiare e scure
    sfondo = BG_CHIARO if (riga + colonna) % 2 == 0 else BG_SCURO

    if pezzo is None:
        # Casella vuota: 3 spazi col colore di sfondo
        return f"{sfondo}   {RESET}"
    
    # Sceglie il colore del testo in base al proprietario del pezzo
    colore_testo = FG_BIANCO if pezzo.colore == "bianco" else FG_NERO
    
    # Formatta la casella: 1 spazio + Lettera + 1 spazio (totale 3 caratteri di larghezza)
    return f"{sfondo}{colore_testo} {pezzo} {RESET}"


def stampa_scacchiera(scacchiera):
    abilita_colori_windows()
    
    # Intestazione colonne
    print("\n     a  b  c  d  e  f  g  h")
    print("   ┌────────────────────────┐")

    for r in range(8):
        numero_riga = 8 - r  # Converte l'indice 0..7 nella notazione 8..1
        
        # Costruisce la riga unendo le caselle formattate
        riga_str = "".join(formatta_casella(r, c, scacchiera[r][c]) for c in range(8))
        
        print(f" {numero_riga} │{riga_str}│ {numero_riga}")

    # Piè di pagina
    print("   └────────────────────────┘")
    print("     a  b  c  d  e  f  g  h\n")

def prendiCoordinate(stringa : string)
    coords = stringa.

    
    return coords
    

def turno_giocatore(scacchiera):
    def mossa():
        init_coords =  prendiCoordinate(input("Inserisci le coordinate della tua pedina"))



        

    print("E' il tuo turno! Cosa farai?")
    print("1. Fai la tua mossa")
    print("2. Guarda mosse precedenti")
    print("3. Resa")

    choice = input()

# ==========================================
# 4. ESECUZIONE
# ==========================================
if __name__ == "__main__":
    board = crea_scacchiera_iniziale()
    stampa_scacchiera(board)

    