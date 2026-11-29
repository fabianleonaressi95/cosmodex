import os
import zipfile
import json

output_dir = os.getcwd()

manifest_data = {
  "background_color": "#ffffff",
  "description": "Start building the best web experiences in record time",
  "dir": "ltr",
  "display": "standalone",
  "name": "app.netlify",
  "orientation": "any",
  "scope": "/",
  "short_name": "app.netlify",
  "start_url": "./index.html",
  "theme_color": "#ffffff",
  "icons": [
    {
      "src": "https://app.netlify.com/favicon.ico",
      "type": "image/x-icon",
      "isSquare": False,
      "isPng": False,
      "isWebp": False,
      "isJpg": False,
      "width": 0,
      "is512x512": False,
      "is256x256": False,
      "is192x192": False
    },
    {
      "src": "https://app.netlify.com/favicon-16x16.png",
      "type": "image/png",
      "sizes": "16x16",
      "isSquare": True,
      "isPng": True,
      "isWebp": False,
      "isJpg": False,
      "width": 16,
      "is512x512": False,
      "is256x256": False,
      "is192x192": False
    },
    {
      "src": "https://app.netlify.com/favicon-32x32.png",
      "type": "image/png",
      "sizes": "32x32",
      "isSquare": True,
      "isPng": True,
      "isWebp": False,
      "isJpg": False,
      "width": 32,
      "is512x512": False,
      "is256x256": False,
      "is192x192": False
    },
    {
      "src": "https://app.netlify.com/favicon-48x48.png",
      "type": "image/png",
      "sizes": "48x48",
      "isSquare": True,
      "isPng": True,
      "isWebp": False,
      "isJpg": False,
      "width": 48,
      "is512x512": False,
      "is256x256": False,
      "is192x192": False
    },
    {
      "src": "https://www.netlify.com/v3/static/favicon/apple-touch-icon.png",
      "type": "image/png",
      "sizes": "180x180",
      "isSquare": True,
      "isPng": True,
      "isWebp": False,
      "isJpg": False,
      "width": 180,
      "is512x512": False,
      "is256x256": False,
      "is192x192": False
    },
    {
      "src": "https://app.netlify.com/og-image-default-app.png",
      "type": "image/png",
      "sizes": "1200x630",
      "isSquare": False,
      "isPng": True,
      "isWebp": False,
      "isJpg": False,
      "width": 1200,
      "is512x512": False,
      "is256x256": False,
      "is192x192": False
    },
    {
      "src": "https://app.netlify.com/favicon.ico",
      "type": "image/x-icon",
      "isSquare": False,
      "isPng": False,
      "isWebp": False,
      "isJpg": False,
      "width": 0,
      "is512x512": False,
      "is256x256": False,
      "is192x192": False
    }
  ]
}

with open(os.path.join(output_dir, "manifest.json"), "w", encoding="utf-8") as f:
    json.dump(manifest_data, f, indent=2)

zip_filename = "cosmodex_pwa_bundle.zip"
if os.path.exists(zip_filename):
    os.remove(zip_filename)

with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
    if os.path.exists("index.html"):
        zipf.write("index.html", "index.html")
    zipf.write("manifest.json", "manifest.json")

print(f"ZIP creato con successo: {os.path.abspath(zip_filename)}")
