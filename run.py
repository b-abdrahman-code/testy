
import os
import zipfile
import gdown

# Google Drive file ID
file_id = "1nVy65mlSdUAvCHVnkontG4vfsyRWgbUg"

# Current script folder
folder = os.path.dirname(os.path.abspath(__file__))

# ZIP destination
zip_path = os.path.join(folder, "downloaded_file.zip")

print("Downloading from Google Drive...")

# Download
url = f"https://drive.google.com/uc?id={file_id}"
gdown.download(url, zip_path, quiet=False)

# Extract ZIP
print("\nExtracting ZIP...")

with zipfile.ZipFile(zip_path, "r") as zip_ref:
    zip_ref.extractall(folder)

    print("\nDone!")
    print(f"ZIP saved in: {folder}")
    print(f"Files extracted into: {folder}")
    