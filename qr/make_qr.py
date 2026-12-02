import os
import segno

URL = "https://fabioterranova.github.io/welcome/"
OUT = os.path.dirname(os.path.abspath(__file__))
BORDER = 4  # Ruhezone (quiet zone), QR-Standard: mindestens 4 Module

qr = segno.make(URL, error="q")  # Fehlerkorrektur Stufe Q
side_modules = qr.symbol_size(scale=1, border=BORDER)[0]  # Module inkl. Rand

# PNG-Skalierung so waehlen, dass die Kantenlaenge >= 1000 px ist
scale = -(-1000 // side_modules)  # aufgerundet
png_path = os.path.join(OUT, "welcome-qr.png")
svg_path = os.path.join(OUT, "welcome-qr.svg")

qr.save(png_path, kind="png", scale=scale, border=BORDER, dark="#000000", light="#FFFFFF")
qr.save(svg_path, kind="svg", scale=10, border=BORDER, dark="#000000", light="#FFFFFF")

w, h = qr.symbol_size(scale=scale, border=BORDER)
print("URL           :", URL)
print("Version/Error :", qr.version, qr.error)
print("Module (Seite):", side_modules, "| Rand:", BORDER)
print("PNG-Scale     :", scale)
print("PNG-Groesse   :", f"{w} x {h} px")
print("PNG           :", png_path)
print("SVG           :", svg_path)
