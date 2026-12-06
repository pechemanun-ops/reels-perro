#!/bin/bash
# Genera todos los videos de contenido.py (2 a la vez). Resultado en final2/
cd "$(dirname "$0")"
mkdir -p final2 trabajo2
N=$(python3 -c "import contenido;print(len(contenido.VIDEOS)-1)")
seq 0 $N | xargs -P 2 -I{} sh -c 'python3 serie2.py {} > trabajo2/log_{}.txt 2>&1; echo hecho {}'
echo TODO_LISTO
