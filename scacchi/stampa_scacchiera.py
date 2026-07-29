# Codici ANSI per colori nel terminale
RESET = "\033[0m"
BG_BIANCO = "\033[47m"  # Sfondo Bianco Chiaro
BG_NERO = "\033[40m"    # Sfondo Nero
FG_BIANCO = "\033[37;1m" # Testo Bianco Brillante
FG_NERO = "\033[30m"     # Testo Nero

def formatta_casella(r, c, pezzo):
    """Formatta un blocco di 3 caratteri per la casella, con colore e pezzo."""
    
    # Determina il colore di sfondo della casella
    # In scacchi, la casella (0,0) - a8 - è bianca.
    # La formula (r+c) % 2 == 0 garantisce l'alternanza corretta.
    sfondo = BG_BIANCO if (r + c) % 2 == 0 else BG_NERO