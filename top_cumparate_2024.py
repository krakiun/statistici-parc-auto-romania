#!/usr/bin/env python3
"""
Script pentru a calcula mașinile cumpărate în 2024
Comparăm datele din 2023 cu cele actuale (2024)
"""

import pandas as pd
import matplotlib.pyplot as plt

def main():
    print("=" * 70)
    print("TOP MASINI CUMPARATE IN 2024")
    print("(Diferența între parcul auto 2024 și 2023)")
    print("=" * 70)

    # Citire date 2024 (actuale)
    df_2024 = pd.read_csv('parc-auto-combustibil.csv', encoding='latin-1')
    if 'Unnamed: 0' in df_2024.columns:
        df_2024 = df_2024.drop('Unnamed: 0', axis=1)

    # Citire date 2023 (separator ; și ghilimele)
    df_2023 = pd.read_csv('parc-auto-combustibil-la-31.12.2023.csv',
                          encoding='utf-8', sep=';', quotechar='"')

    # Verificăm structura
    print(f"\nDate 2024: {df_2024['TOTAL_VEHICULE'].sum():,} vehicule".replace(",", "."))
    print(f"Date 2023: {df_2023['TOTAL_VEHICULE'].sum():,} vehicule".replace(",", "."))

    # Convertim TOTAL_VEHICULE la numeric pentru 2023 (poate fi string)
    df_2023['TOTAL_VEHICULE'] = pd.to_numeric(df_2023['TOTAL_VEHICULE'], errors='coerce').fillna(0).astype(int)

    diferenta_totala = df_2024['TOTAL_VEHICULE'].sum() - df_2023['TOTAL_VEHICULE'].sum()
    print(f"\nVehicule noi în 2024: {diferenta_totala:,}".replace(",", "."))

    # ==================== TOP BRANDURI CUMPARATE IN 2024 ====================
    print("\n" + "=" * 70)
    print("TOP 20 BRANDURI CUMPARATE IN 2024")
    print("=" * 70)

    # Grupăm pe marcă
    marci_2024 = df_2024.groupby('MARCA')['TOTAL_VEHICULE'].sum()
    marci_2023 = df_2023.groupby('MARCA')['TOTAL_VEHICULE'].sum()

    # Calculăm diferența
    marci_noi = (marci_2024 - marci_2023.reindex(marci_2024.index, fill_value=0)).sort_values(ascending=False)

    # Filtrăm doar valorile pozitive (mărci care au crescut)
    marci_noi_pozitive = marci_noi[marci_noi > 0]
    total_noi = marci_noi_pozitive.sum()

    print(f"\n{'Nr':<4} {'Marca':<25} {'Vehicule Noi':>15} {'%':>8}")
    print("-" * 55)
    for i, (marca, val) in enumerate(marci_noi_pozitive.head(20).items(), 1):
        procent = (val / total_noi) * 100
        print(f"{i:<4} {marca:<25} {val:>15,} {procent:>7.1f}%".replace(",", "."))

    # Grafic branduri
    top20_marci = marci_noi_pozitive.head(20)
    fig, ax = plt.subplots(figsize=(14, 10))
    top20_reversed = top20_marci.iloc[::-1]
    colors = plt.cm.Greens([(i + 5) / 25 for i in range(len(top20_reversed))])
    bars = ax.barh(range(len(top20_reversed)), top20_reversed.values, color=colors)
    for i, val in enumerate(top20_reversed.values):
        procent = (val / total_noi) * 100
        ax.text(val + max(top20_reversed.values) * 0.01, i,
                f'{int(val):,} ({procent:.1f}%)'.replace(',', '.'),
                va='center', fontsize=10, fontweight='bold')
    ax.set_yticks(range(len(top20_reversed)))
    ax.set_yticklabels(top20_reversed.index, fontsize=11)
    ax.set_xlabel('Vehicule Noi', fontsize=12, fontweight='bold')
    ax.set_title(f'Top 20 Branduri Cumpărate în 2024\nTotal vehicule noi: {int(total_noi):,}'.replace(',', '.'),
                 fontsize=16, fontweight='bold', pad=20)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    plt.tight_layout()
    plt.savefig('top20_branduri_cumparate_2024.png', dpi=150, bbox_inches='tight', facecolor='white')
    plt.close()
    print("\nGrafic salvat: top20_branduri_cumparate_2024.png")

    # ==================== TOP MODELE CUMPARATE IN 2024 ====================
    print("\n" + "=" * 70)
    print("TOP 100 MODELE CUMPARATE IN 2024")
    print("=" * 70)

    # Filtrăm doar rândurile cu model specificat
    df_2024_model = df_2024[df_2024['DESCRIERE_COMERCIALA'].notna() &
                            (df_2024['DESCRIERE_COMERCIALA'].str.strip() != '')].copy()
    df_2024_model['MODEL'] = df_2024_model['MARCA'] + ' ' + df_2024_model['DESCRIERE_COMERCIALA']

    df_2023_model = df_2023[df_2023['DESCRIERE_COMERCIALA'].notna() &
                            (df_2023['DESCRIERE_COMERCIALA'].str.strip() != '')].copy()
    df_2023_model['MODEL'] = df_2023_model['MARCA'] + ' ' + df_2023_model['DESCRIERE_COMERCIALA']

    # Grupăm pe model
    modele_2024 = df_2024_model.groupby('MODEL')['TOTAL_VEHICULE'].sum()
    modele_2023 = df_2023_model.groupby('MODEL')['TOTAL_VEHICULE'].sum()

    # Calculăm diferența
    modele_noi = (modele_2024 - modele_2023.reindex(modele_2024.index, fill_value=0)).sort_values(ascending=False)

    # Filtrăm doar valorile pozitive
    modele_noi_pozitive = modele_noi[modele_noi > 0]
    total_modele_noi = modele_noi_pozitive.sum()

    print(f"\n{'Nr':<4} {'Model':<40} {'Vehicule Noi':>12} {'%':>8}")
    print("-" * 66)
    for i, (model, val) in enumerate(modele_noi_pozitive.head(100).items(), 1):
        procent = (val / total_modele_noi) * 100
        model_display = model[:38] + '..' if len(model) > 40 else model
        print(f"{i:<4} {model_display:<40} {val:>12,} {procent:>7.1f}%".replace(",", "."))

    # Grafic modele
    top20_modele = modele_noi_pozitive.head(20)
    fig, ax = plt.subplots(figsize=(14, 10))
    top20_reversed = top20_modele.iloc[::-1]
    colors = plt.cm.Blues([(i + 5) / 25 for i in range(len(top20_reversed))])
    bars = ax.barh(range(len(top20_reversed)), top20_reversed.values, color=colors)
    for i, val in enumerate(top20_reversed.values):
        procent = (val / total_modele_noi) * 100
        ax.text(val + max(top20_reversed.values) * 0.01, i,
                f'{int(val):,} ({procent:.1f}%)'.replace(',', '.'),
                va='center', fontsize=10, fontweight='bold')
    ax.set_yticks(range(len(top20_reversed)))
    ax.set_yticklabels(top20_reversed.index, fontsize=10)
    ax.set_xlabel('Vehicule Noi', fontsize=12, fontweight='bold')
    ax.set_title(f'Top 20 Modele Cumpărate în 2024\nTotal vehicule noi: {int(total_modele_noi):,}'.replace(',', '.'),
                 fontsize=16, fontweight='bold', pad=20)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    plt.tight_layout()
    plt.savefig('top20_modele_cumparate_2024.png', dpi=150, bbox_inches='tight', facecolor='white')
    plt.close()
    print("\nGrafic salvat: top20_modele_cumparate_2024.png")

    # Export CSV
    export_marci = marci_noi_pozitive.reset_index()
    export_marci.columns = ['MARCA', 'VEHICULE_NOI_2024']
    export_marci['PROCENT'] = (export_marci['VEHICULE_NOI_2024'] / total_noi * 100).round(2)
    export_marci.insert(0, 'NR', range(1, len(export_marci) + 1))
    export_marci.to_csv('top_branduri_cumparate_2024.csv', index=False, encoding='utf-8-sig')

    export_modele = modele_noi_pozitive.reset_index()
    export_modele.columns = ['MODEL', 'VEHICULE_NOI_2024']
    export_modele['PROCENT'] = (export_modele['VEHICULE_NOI_2024'] / total_modele_noi * 100).round(2)
    export_modele.insert(0, 'NR', range(1, len(export_modele) + 1))
    export_modele.to_csv('top_modele_cumparate_2024.csv', index=False, encoding='utf-8-sig')

    print("\n" + "=" * 70)
    print("EXPORT COMPLET!")
    print("- top_branduri_cumparate_2024.csv")
    print("- top_modele_cumparate_2024.csv")
    print("=" * 70)

if __name__ == "__main__":
    main()
