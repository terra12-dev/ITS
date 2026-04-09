#!/usr/bin/env bash

# Explain the purpose of the script commenting line by line
set -e  # Interrompi script se errore


# VARIABILI COSTANTI #
APP_NAME="myapp"
APP_VERSION="1.0.0"
SRC_DIR="./build"
TARGET_DIR="/opt/$APP_NAME"
BIN_NAME="myapp.sh"
#######################

# Print stupido
echo "Installazione di $APP_NAME versione $APP_VERSION"

# Creo cartella /opt/myapp
sudo mkdir -p "$TARGET_DIR"

# Copio tutti i file (ricorsivo) dalla cartella ./build alla cartella da noi creata
sudo cp -r "$SRC_DIR/"* "$TARGET_DIR/"

# Se la nostra cartella ha config.example.json 
if [ -f "$TARGET_DIR/config.example.json" ]; then
  # Cambiagli nome a config.json
  sudo mv "$TARGET_DIR/config.example.json" "$TARGET_DIR/config.json"
fi

# Da il permesso di eseguire il fille myapp.sh a tutti, non specificando proprietario(u), gruppo(g), o altri(o)
sudo chmod +x "$TARGET_DIR/$BIN_NAME"

# Massima restrizione, solo il proprietario può leggere e scrivere
sudo chmod 600 "$TARGET_DIR/config.json" || true

# Creo un collegamento del file myapp.sh a /usr/local/bin/myapp
sudo ln -sf "$TARGET_DIR/$BIN_NAME" /usr/local/bin/$APP_NAME

# Esporta per sessioni future, APP_HOME sarà la nostra directory e stessa cosa il path (credo)
export APP_HOME="$TARGET_DIR"
export PATH="$TARGET_DIR:$PATH"

# print stupidi
echo "APP_HOME=$APP_HOME"
echo "Installazione completata"
