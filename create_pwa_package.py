#!/usr/bin/env python3
"""
create_pwa_package.py
Crea manifest.json, index.html, genera un'icona PNG 192x192 semplice e
crea pwa_package.zip contenente:
- manifest.json
- index.html
- icons/icon-192.png

Uso:
  python3 create_pwa_package.py
Requisiti:
  Pillow (PIL). Se non è installato: pip install pillow
"""

import json
import os
import zipfile
import sys

try:
    from PIL import Image, ImageDraw
except ImportError:
    print("Errore: manca la libreria Pillow (PIL). Installa con:")
    print("  pip install pillow")
    sys.exit(1)

ROOT = os.path.abspath(os.getcwd())
ICONS_DIR = os.path.join(ROOT, "icons")
ICON_PATH = os.path.join(ICONS_DIR, "icon-192.png")
MANIFEST_PATH = os.path.join(ROOT, "manifest.json")
INDEX_PATH = os.path.join(ROOT, "index.html")
ZIP_PATH = os.path.join(ROOT, "pwa_package.zip")


manifest = {
    "name": "Cosmodex PWA",
    "short_name": "Cosmodex",
    "description": "Progressive Web App package generato per PWABuilder.",
    "lang": "it",
    "start_url": "./",
    "scope": "./",
    "display": "standalone",
    "orientation": "portrait",
    "background_color": "#ffffff",
    "theme_color": "#0b74ff",
    "prefer_related_applications": False,
    "icons": [
        {
            "src": "icons/icon-192.png",
            "sizes": "192x192",
            "type": "image/png",
            "purpose": "any"
        }
    ]
}

index_html = """<!doctype html>
<html lang="it">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width,initial-scale=1" />
    <meta name="theme-color" content="#0b74ff" />
    <title>Cosmodex PWA</title>

    <!-- Collegamento al manifest richiesto -->
    <link rel="manifest" href="./manifest.json">

    <!-- Icona per browser legacy / favicon fallback (PNG da 192x192) -->
    <link rel="icon" type="image/png" sizes="192x192" href="icons/icon-192.png">
  </head>
  <body>
    <main>
      <h1>Cosmodex PWA</h1>
      <p>Pacchetto PWA generato: manifest.json collegato correttamente.</p>
    </main>
  </body>
</html>
"""

def ensure_dir(path):
    if not os.path.exists(path):
        os.makedirs(path, exist_ok=True)

def generate_icon(path, size=(192, 192)):
    # Crea un'icona semplice: sfondo blu con cerchio bianco centrale
    img = Image.new("RGBA", size, (11, 116, 255, 255))  # blu tema
    draw = ImageDraw.Draw(img)
    # cerchio bianco interno con margine
    margin = int(size[0] * 0.15)
    draw.ellipse([margin, margin, size[0] - margin - 1, size[1] - margin - 1], fill=(255,255,255,255))
    img.save(path, format="PNG")
    print(f"Icona generata: {path}")

def write_manifest(path, content_dict):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(content_dict, f, ensure_ascii=False, indent=2)
    print(f"manifest.json creato: {path}")

def write_index(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"index.html creato: {path}")

def make_zip(zip_path, files):
    # files: list of tuples (filepath_on_disk, arcname_inside_zip)
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for src, arc in files:
            zf.write(src, arc)
    print(f"ZIP creato: {zip_path}")

def main():
    ensure_dir(ICONS_DIR)
    generate_icon(ICON_PATH)
    write_manifest(MANIFEST_PATH, manifest)
    write_index(INDEX_PATH, index_html)

    files_to_zip = [
        (MANIFEST_PATH, "manifest.json"),
        (INDEX_PATH, "index.html"),
        (ICON_PATH, os.path.join("icons", "icon-192.png"))
    ]
    # Rimuove ZIP preesistente se esiste
    if os.path.exists(ZIP_PATH):
        os.remove(ZIP_PATH)
    make_zip(ZIP_PATH, files_to_zip)
    print("Operazione completata. File creati nella radice:")
    print(f" - {os.path.relpath(MANIFEST_PATH, ROOT)}")
    print(f" - {os.path.relpath(INDEX_PATH, ROOT)}")
    print(f" - {os.path.relpath(ICON_PATH, ROOT)}")
    print(f" - {os.path.relpath(ZIP_PATH, ROOT)}")

if __name__ == "__main__":
    main()