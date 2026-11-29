"""Vérifications simples avant d'accepter une contribution."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []
warnings = []

required = ["README.md", "CLAUDE.md", "LICENSE", "CONTRIBUTING.md", "PRIVACY.md"]
for name in required:
    if not (ROOT / name).is_file():
        errors.append(f"Fichier requis manquant : {name}")

blocked_parts = {".git", "__pycache__", ".venv", "venv", "node_modules"}
blocked_suffixes = {".pyc", ".pyo", ".env", ".pem", ".p12", ".key"}
max_size = 10 * 1024 * 1024

for path in ROOT.rglob("*"):
    if not path.is_file():
        continue
    rel = path.relative_to(ROOT)
    if any(part in blocked_parts for part in rel.parts):
        errors.append(f"Fichier/dossier technique interdit dans le dépôt : {rel}")
    if path.suffix.lower() in blocked_suffixes or path.name == ".env":
        errors.append(f"Fichier potentiellement sensible : {rel}")
    try:
        if path.stat().st_size > max_size:
            warnings.append(f"Fichier volumineux (>10 Mo), vérifier les droits et l'utilité : {rel}")
    except OSError:
        errors.append(f"Impossible de lire : {rel}")

print("=== Vérification du dépôt ===")
for item in warnings:
    print("AVERTISSEMENT :", item)
for item in errors:
    print("ERREUR :", item)

if errors:
    print(f"Échec : {len(errors)} problème(s).")
    sys.exit(1)
print(f"OK : fichiers requis présents. {len(warnings)} avertissement(s).")
print("Note : ce contrôle ne détecte pas tous les secrets ni les problèmes de droits.")
