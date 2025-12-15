#!/bin/bash

unalias python pip 2>/dev/null
unalias py 2>/dev/null
unalias pip 2>/dev/null

# Attiva la virtualenv per la shell chiamante
# (funziona solo se lanciato con 'source ./scripts/py_env.sh' o '. ./scripts/py_env.sh')
if [ -f .venv/bin/activate ]; then
    source .venv/bin/activate
else
    echo "Virtual environment non trovato in .venv/"
    return 1 2>/dev/null || exit 1
fi

# Variabili di utilità facoltative (non necessarie per pip/python locali, ma utili per alias)
export py="$(pwd)/.venv/bin/python"
export python="$(pwd)/.venv/bin/python"
export pip="$(pwd)/.venv/bin/pip"

echo "Virtualenv attivata: $(which python)"
echo "pip eseguibile:      $(which pip)"
python --version
pip --version