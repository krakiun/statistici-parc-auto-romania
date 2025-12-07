#!/usr/bin/env python3
"""
Script pentru generarea listei complete de modele cu numărul de exemplare în România
"""

import pandas as pd

def main():
    # Citire fișier CSV
    df = pd.read_csv('parc-auto-combustibil.csv', encoding='latin-1')

    # Curățare date
    if 'Unnamed: 0' in df.columns:
        df = df.drop('Unnamed: 0', axis=1)

    # Combinăm marca cu descrierea comercială pentru model complet
    df['MODEL'] = df.apply(
        lambda row: f"{row['MARCA']} {row['DESCRIERE_COMERCIALA']}"
        if pd.notna(row['DESCRIERE_COMERCIALA']) and str(row['DESCRIERE_COMERCIALA']).strip()
        else str(row['MARCA']),
        axis=1
    )

    # Grupăm pe model și calculăm totalul
    modele = df.groupby('MODEL')['TOTAL_VEHICULE'].sum().sort_values(ascending=False)

    # Total general
    total_national = modele.sum()

    # Export în CSV
    export_df = modele.reset_index()
    export_df.columns = ['MODEL', 'TOTAL_EXEMPLARE']
    export_df['PROCENT'] = (export_df['TOTAL_EXEMPLARE'] / total_national * 100).round(2)
    export_df.insert(0, 'NR', range(1, len(export_df) + 1))
    export_df.to_csv('lista_modele_export.csv', index=False, encoding='utf-8-sig')

    print(f"Total modele unice: {len(modele):,}".replace(",", "."))
    print(f"Total vehicule: {total_national:,}".replace(",", "."))
    print(f"\nFișier salvat: lista_modele_export.csv")

if __name__ == "__main__":
    main()
