"""Génère un index lisible des connaissances du dépôt."""
from pathlib import Path

root = Path(__file__).resolve().parents[1]
groups = {
    "Skills": root / "skills",
    "Outils": root / "tools",
    "Références": root / "references",
    "Apprentissage": root / "apprentissage",
}
lines = ["# Index de la mémoire", "", "Index généré automatiquement. Ne pas modifier à la main.", ""]
for title, folder in groups.items():
    lines += [f"## {title}", ""]
    if folder.exists():
        files = sorted(p for p in folder.rglob("*") if p.is_file()
                       and p.name != "__init__.py"
                       and "__pycache__" not in p.parts
                       and p.suffix not in {".pyc", ".pyo"})
        if files:
            for p in files:
                rel = p.relative_to(root).as_posix()
                lines.append(f"- `{rel}`")
        else:
            lines.append("- Aucun fichier pour le moment.")
    else:
        lines.append("- Dossier absent pour le moment.")
    lines.append("")
(root / "INDEX.md").write_text("\n".join(lines), encoding="utf-8")
print("INDEX.md mis à jour.")
