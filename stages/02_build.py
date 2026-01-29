import pandas as pd
import os
import re

def clean_column_name(col):
    col = str(col).strip()
    col = col.replace(' ', '_').replace('/', '_').replace('-', '_').replace('.', '_')
    col = re.sub(r'[^a-zA-Z0-9_]', '', col)
    col = re.sub(r'_+', '_', col)
    return col.lower()

def build():
    os.makedirs("brick", exist_ok=True)
    input_path = "download/ligands.csv"
    output_path = "brick/guidetopharmacology_ligands.parquet"
    
    print(f"Reading {input_path}")
    
    with open(input_path, 'r') as f:
        line0 = f.readline()
        
    skip_rows = 0
    if "GtoPdb Version" in line0:
        skip_rows = 1
        print("Detected version header, skipping 1 row.")
        
    # Force comma separator just in case
    df = pd.read_csv(input_path, skiprows=skip_rows, low_memory=False, sep=',')

    df.columns = [clean_column_name(c) for c in df.columns]
    
    print("Columns:", df.columns.tolist())
    
    # Rename specific columns if they are standard chemical identifiers
    rename_map = {}
    if 'smiles' in df.columns:
        rename_map['smiles'] = 'smiles'
    if 'inchikey' in df.columns:
        rename_map['inchikey'] = 'inchikey'
    if 'inchi' in df.columns:
        rename_map['inchi'] = 'inchi'
    if 'ligand_id' in df.columns:
        rename_map['ligand_id'] = 'ligand_id'
        
    if rename_map:
        df = df.rename(columns=rename_map)

    # Clean up identifiers
    if 'ligand_id' in df.columns:
        df['ligand_id'] = pd.to_numeric(df['ligand_id'], errors='coerce').astype('Int64')
        
    # PubChem CID
    if 'pubchem_cid' in df.columns:
        df['pubchem_cid'] = pd.to_numeric(df['pubchem_cid'], errors='coerce').astype('Int64')

    df.to_parquet(output_path, index=False)
    print(f"Written {len(df)} records to {output_path}")

if __name__ == "__main__":
    build()
