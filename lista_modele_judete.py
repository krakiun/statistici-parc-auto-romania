#!/usr/bin/env python3
"""
Script pentru generarea listei de modele per județ cu numărul de exemplare
"""

import pandas as pd
import os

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

    # Creăm folder pentru exporturi
    output_folder = 'modele_per_judet'
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    # Lista județelor
    judete = sorted(df['JUDET'].unique())

    print(f"Generare statistici pentru {len(judete)} județe...\n")

    for judet in judete:
        # Filtrăm datele pentru județul curent
        df_judet = df[df['JUDET'] == judet]

        # Grupăm pe model și calculăm totalul
        modele = df_judet.groupby('MODEL')['TOTAL_VEHICULE'].sum().sort_values(ascending=False)

        # Total județ
        total_judet = modele.sum()

        # Export în CSV
        export_df = modele.reset_index()
        export_df.columns = ['MODEL', 'TOTAL_EXEMPLARE']
        export_df['PROCENT'] = (export_df['TOTAL_EXEMPLARE'] / total_judet * 100).round(2)
        export_df.insert(0, 'NR', range(1, len(export_df) + 1))

        # Nume fișier curat (fără caractere speciale)
        filename = f"{output_folder}/{judet.lower().replace(' ', '_')}_modele.csv"
        export_df.to_csv(filename, index=False, encoding='utf-8-sig')

        print(f"{judet}: {len(modele):,} modele, {total_judet:,} vehicule".replace(",", "."))

    print(f"\nFișiere salvate în folderul: {output_folder}/")

if __name__ == "__main__":
    main()
