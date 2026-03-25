#!/bin/sh
set -e

echo "[ENTRYPOINT] Aguardando MySQL estar pronto..."

python wait_for_db.py

echo "[ENTRYPOINT] MySQL está pronto. Iniciando o servidor Flask..."
exec python app.py