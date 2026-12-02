# welcome – Kulm Staff Guide

Öffentliche Willkommens-/Onboarding-Seite für neue Mitarbeitende der Kulm Group.
Neue Mitarbeitende ohne Firmen-Mailadresse scannen einen QR-Code mit dem privaten
Smartphone und öffnen die Seite direkt im Browser – ohne Anmeldung.

## Adresse (live)

https://fabioterranova.github.io/welcome/

Ausgeliefert über **GitHub Pages** (Branch `main`, Hauptverzeichnis `/`), HTTPS erzwungen.

## Inhalt des Repositories

- `index.html` – die komplette Seite (in sich geschlossen, Bilder und die Schrift
  „GT Alpina" sind eingebettet; die Schriften Newsreader/Figtree werden von Google Fonts
  geladen). Enthält `<meta name="robots" content="noindex, nofollow">`.
- `.nojekyll` – schaltet die Jekyll-Verarbeitung von GitHub Pages ab.
- `qr/` – QR-Code auf die Live-Adresse:
  - `welcome-qr.svg` (Vektor)
  - `welcome-qr.png` (1025×1025 px)
  - `make_qr.py` – Skript, das beide Dateien erzeugt (Fehlerkorrektur Stufe Q, Rand 4).

## Seite aktualisieren

1. Neue Version als `index.html` in dieses Verzeichnis legen (gleicher Dateiname).
2. Änderung committen und pushen:
   ```
   git add index.html
   git commit -m "Update staff guide"
   git push
   ```
3. GitHub Pages baut automatisch neu; nach etwa ein bis zwei Minuten ist die
   neue Version unter der Live-Adresse sichtbar.

Die Adresse und damit der QR-Code bleiben gleich – der QR-Code muss **nicht** neu
erzeugt werden, solange die URL unverändert bleibt.

## Wichtig

Dieses Repository ist **öffentlich** (inklusive der gesamten Git-Historie). Keine
Passwörter, Zugangsdaten, personenbezogenen Daten oder vertraulichen internen Abläufe
hinzufügen.
