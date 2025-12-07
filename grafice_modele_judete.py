#!/usr/bin/env python3
"""
Script pentru generarea graficelor Top 20 modele per județ
"""

import pandas as pd
import matplotlib.pyplot as plt
import os

def main():
    # Citire fișier CSV
    df = pd.read_csv('parc-auto-combustibil.csv', encoding='latin-1')

    # Curățare date
    if 'Unnamed: 0' in df.columns:
        df = df.drop('Unnamed: 0', axis=1)

    # Filtrăm doar rândurile care au model specificat (DESCRIERE_COMERCIALA)
    df = df[df['DESCRIERE_COMERCIALA'].notna() & (df['DESCRIERE_COMERCIALA'].str.strip() != '')].copy()

    # Combinăm marca cu descrierea comercială pentru model complet
    df['MODEL'] = df['MARCA'] + ' ' + df['DESCRIERE_COMERCIALA']

    # Creăm folder pentru grafice
    output_folder = 'grafice_judete'
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    # Lista județelor
    judete = sorted(df['JUDET'].unique())

    print(f"Generare grafice pentru {len(judete)} județe...\n")

    for judet in judete:
        # Filtrăm datele pentru județul curent
        df_judet = df[df['JUDET'] == judet]

        # Grupăm pe model și calculăm totalul - Top 20
        modele = df_judet.groupby('MODEL')['TOTAL_VEHICULE'].sum().sort_values(ascending=False).head(20)

        # Total județ
        total_judet = df_judet['TOTAL_VEHICULE'].sum()

        # Creăm graficul
        fig, ax = plt.subplots(figsize=(14, 10))

        # Inversăm pentru a avea cel mai popular sus
        modele_reversed = modele.iloc[::-1]

        # Bare orizontale
        bars = ax.barh(range(len(modele_reversed)), modele_reversed.values, color='#2E86AB')

        # Adăugăm valorile pe bare
        for i, (bar, val) in enumerate(zip(bars, modele_reversed.values)):
            ax.text(val + max(modele_reversed.values) * 0.01, i, f'{val:,}'.replace(',', '.'),
                    va='center', fontsize=9, fontweight='bold')

        # Configurare axe
        ax.set_yticks(range(len(modele_reversed)))
        ax.set_yticklabels(modele_reversed.index, fontsize=10)
        ax.set_xlabel('Număr Exemplare', fontsize=12, fontweight='bold')
        ax.set_title(f'Top 20 Modele Vehicule - {judet}\nTotal: {total_judet:,} vehicule'.replace(',', '.'),
                     fontsize=14, fontweight='bold', pad=20)

        # Eliminăm marginile de sus și dreapta
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)

        # Ajustăm layout
        plt.tight_layout()

        # Salvăm graficul
        filename = f"{output_folder}/{judet.lower().replace(' ', '_')}_top20.png"
        plt.savefig(filename, dpi=150, bbox_inches='tight', facecolor='white')
        plt.close()

        print(f"✓ {judet}")

    print(f"\nGrafice salvate în folderul: {output_folder}/")

if __name__ == "__main__":
    main()
