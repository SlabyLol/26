# Linux / Debian Befehlszettel

Dichter 3-spaltiger Cheat-Sheet mit über 300 Linux/Debian-Befehlen (2 Seiten A4).

## Dateien

- `debian_cheatsheet.py` – Generator-Skript (ReportLab)
- `linux_debian_befehle.pdf.b64` – PDF als Base64 (falls vorhanden)

## PDF erzeugen

```bash
pip install reportlab
python3 debian_cheatsheet.py
```

Das erzeugt `linux_debian_befehle.pdf`.

Falls die Base64-Datei korrekt ist:

```bash
base64 -d linux_debian_befehle.pdf.b64 > linux_debian_befehle.pdf
```

Erstellt mit Grok.
