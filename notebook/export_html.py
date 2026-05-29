#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script pour exporter le notebook en HTML sans réexécuter les cellules
"""

import subprocess
import sys

notebook_file = "TP_velo_sujet.ipynb"
output_file = "TP_velo_sujet.html"

# Export sans réexécution (les cellules doivent déjà être exécutées dans VS Code)
cmd = [
    sys.executable, "-m", "jupyter", "nbconvert",
    "--to", "html",
    notebook_file
]

print(f"Export de {notebook_file} vers {output_file}...")
print(f"Commande: {' '.join(cmd)}")

try:
    result = subprocess.run(cmd, capture_output=True, text=True, check=True)
    print(f"\n✓ Export réussi !")
    print(result.stdout)
except subprocess.CalledProcessError as e:
    print(f"\n✗ Erreur lors de l'export:")
    print(e.stderr)
    sys.exit(1)
