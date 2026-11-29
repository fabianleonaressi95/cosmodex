import os
import zipfile

def make_zip():
    zip_name = "cosmodex_pwa_bundle.zip"
    with zipfile.ZipFile(zip_name, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk('.'):
            for file in files:
                if file.endswith('.zip') or file.startswith('.'):
                    continue
                full_path = os.path.join(root, file)
                rel_path = os.path.relpath(full_path, '.')
                zipf.write(full_path, rel_path)
    print(f"ZIP generato con successo: {os.path.abspath(zip_name)}")

if __name__ == '__main__':
    make_zip()
