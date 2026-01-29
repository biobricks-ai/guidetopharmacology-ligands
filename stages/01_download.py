import os
import requests

def download_file(url, filename):
    response = requests.get(url, stream=True)
    response.raise_for_status()
    with open(filename, 'wb') as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)

if __name__ == "__main__":
    os.makedirs("download", exist_ok=True)
    url = "https://www.guidetopharmacology.org/DATA/ligands.csv"
    output_path = "download/ligands.csv"
    print(f"Downloading {url} to {output_path}")
    download_file(url, output_path)
