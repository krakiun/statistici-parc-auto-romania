#!/usr/bin/env python3
"""
Script pentru generarea graficului Top 20 branduri (mărci) în România
"""

import pandas as pd
import matplotlib.pyplot as plt

def main():
    # Citire fișier CSV
    df = pd.read_csv('parc-auto-combustibil.csv', encoding='latin-1')

    # Curățare date
    if 'Unnamed: 0' in df.columns:
        df = df.drop('Unnamed: 0', axis=1)

    # Grupăm pe marcă și calculăm totalul - Top 20
    marci = df.groupby('MARCA')['TOTAL_VEHICULE'].sum().sort_values(ascending=False).head(20)

    # Total național
    total_national = df['TOTAL_VEHICULE'].sum()

    # Creăm graficul
    fig, ax = plt.subplots(figsize=(14, 10))

    # Inversăm pentru a avea cel mai popular sus
    marci_reversed = marci.iloc[::-1]

    # Bare orizontale cu gradient de culori
    colors = plt.cm.Greens([(i + 5) / 25 for i in range(len(marci_reversed))])
    bars = ax.barh(range(len(marci_reversed)), marci_reversed.values, color=colors)

    # Adăugăm valorile pe bare
    for i, (bar, val) in enumerate(zip(bars, marci_reversed.values)):
        procent = (val / total_national) * 100
        ax.text(val + max(marci_reversed.values) * 0.01, i,
                f'{val:,} ({procent:.1f}%)'.replace(',', '.'),
                va='center', fontsize=10, fontweight='bold')

    # Configurare axe
    ax.set_yticks(range(len(marci_reversed)))
    ax.set_yticklabels(marci_reversed.index, fontsize=11)
    ax.set_xlabel('Număr Exemplare', fontsize=12, fontweight='bold')
    ax.set_title(f'Top 20 Branduri Auto în România\nTotal: {total_national:,} vehicule'.replace(',', '.'),
                 fontsize=16, fontweight='bold', pad=20)

    # Eliminăm marginile de sus și dreapta
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    # Ajustăm layout
    plt.tight_layout()

    # Salvăm graficul
    plt.savefig('top20_branduri_romania.png', dpi=150, bbox_inches='tight', facecolor='white')
    plt.close()

    print("Grafic salvat: top20_branduri_romania.png")

if __name__ == "__main__":
    main()
