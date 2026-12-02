#!/bin/bash
# Retoma a migração de fotos (idempotente: pula o que já está em workers.dev).
gcloud config set project controle-financeiro-20b67 >/dev/null
curl -sL https://raw.githubusercontent.com/franze2812/matrix-tool/main/migrar4.py -o ~/migrar4.py
nohup python3 -u ~/migrar4.py > ~/migracao_log.txt 2>&1 < /dev/null &
disown
echo "PID=$!"
