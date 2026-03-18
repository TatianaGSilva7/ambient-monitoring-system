set -e

echo "[ENTRYPOINT] Aguardando MySQL estar pronto..."

python wait_for_db_py

echo "[ENTRYPOINT] MySQL está pronto. Iniciando o servidor Flask..."
python app.py