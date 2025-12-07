#!/usr/bin/env python3
"""
Script pentru generarea graficului Top 20 modele în România
"""

import pandas as pd
import matplotlib.pyplot as plt

def main():
    # Citire fișier CSV
    df = pd.read_csv('parc-auto-combustibil.csv', encoding='latin-1')

    # Curățare date
    if 'Unnamed: 0' in df.columns:
        df = df.drop('Unnamed: 0', axis=1)

    # Filtrăm doar rândurile care au model specificat (DESCRIERE_COMERCIALA)
    df_cu_model = df[df['DESCRIERE_COMERCIALA'].notna() & (df['DESCRIERE_COMERCIALA'].str.strip() != '')]

    # Combinăm marca cu descrierea comercială pentru model complet
    df_cu_model['MODEL'] = df_cu_model['MARCA'] + ' ' + df_cu_model['DESCRIERE_COMERCIALA']

    # Grupăm pe model și calculăm totalul - Top 20
    modele = df_cu_model.groupby('MODEL')['TOTAL_VEHICULE'].sum().sort_values(ascending=False).head(20)

    # Total național
    total_national = df['TOTAL_VEHICULE'].sum()

    # Creăm graficul
    fig, ax = plt.subplots(figsize=(14, 10))

    # Inversăm pentru a avea cel mai popular sus
    modele_reversed = modele.iloc[::-1]

    # Bare orizontale cu gradient de culori
    colors = plt.cm.Blues([(i + 5) / 25 for i in range(len(modele_reversed))])
    bars = ax.barh(range(len(modele_reversed)), modele_reversed.values, color=colors)

    # Adăugăm valorile pe bare
    for i, (bar, val) in enumerate(zip(bars, modele_reversed.values)):
        procent = (val / total_national) * 100
        ax.text(val + max(modele_reversed.values) * 0.01, i,
                f'{val:,} ({procent:.1f}%)'.replace(',', '.'),
                va='center', fontsize=10, fontweight='bold')

    # Configurare axe
    ax.set_yticks(range(len(modele_reversed)))
    ax.set_yticklabels(modele_reversed.index, fontsize=11)
    ax.set_xlabel('Număr Exemplare', fontsize=12, fontweight='bold')
    ax.set_title(f'Top 20 Modele Vehicule în România\nTotal: {total_national:,} vehicule'.replace(',', '.'),
                 fontsize=16, fontweight='bold', pad=20)

    # Eliminăm marginile de sus și dreapta
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    # Ajustăm layout
    plt.tight_layout()

    # Salvăm graficul
    plt.savefig('top20_modele_romania.png', dpi=150, bbox_inches='tight', facecolor='white')
    plt.close()

    print("Grafic salvat: top20_modele_romania.png")

if __name__ == "__main__":
    main()
