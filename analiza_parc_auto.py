#!/usr/bin/env python3
"""
Script pentru analiza parcului auto din România
Statistici: modele populare, total pe județe, total național, electric vs combustibil
"""

import pandas as pd
from collections import defaultdict

def main():
    # Citire fișiere CSV
    print("=" * 70)
    print("ANALIZA PARCULUI AUTO DIN ROMANIA")
    print("=" * 70)

    # Folosim fișierul cu combustibil pentru analiza completă
    df = pd.read_csv('parc-auto-combustibil.csv', encoding='latin-1')

    # Curățare date - eliminăm coloana index nenumită
    if 'Unnamed: 0' in df.columns:
        df = df.drop('Unnamed: 0', axis=1)

    # 1. TOTAL MAȘINI PE ȚARĂ
    print("\n" + "=" * 70)
    print("1. TOTAL VEHICULE IN ROMANIA")
    print("=" * 70)
    total_national = df['TOTAL_VEHICULE'].sum()
    print(f"\nTotal vehicule înregistrate: {total_national:,}".replace(",", "."))

    # 2. TOTAL MAȘINI PE JUDEȚ
    print("\n" + "=" * 70)
    print("2. TOTAL VEHICULE PE JUDETE (ordonate descrescător)")
    print("=" * 70)
    vehicule_judete = df.groupby('JUDET')['TOTAL_VEHICULE'].sum().sort_values(ascending=False)
    print(f"\n{'Județ':<20} {'Total Vehicule':>15}")
    print("-" * 37)
    for judet, total in vehicule_judete.items():
        print(f"{judet:<20} {total:>15,}".replace(",", "."))

    # 3. VEHICULE ELECTRICE vs COMBUSTIBIL
    print("\n" + "=" * 70)
    print("3. VEHICULE ELECTRICE vs COMBUSTIBIL")
    print("=" * 70)

    # Definim tipurile de combustibil
    combustibili_electrici = ['ELECTRIC', 'ELECTRICITATE']
    combustibili_fosili = ['BENZINA', 'MOTORINA', 'GPL', 'GNC', 'GNL', 'HIDROGEN']
    combustibili_hibrizi = ['BENZINA + ELECTRIC', 'MOTORINA + ELECTRIC', 'HIBRID',
                           'BENZINA + ELECTRICITATE', 'MOTORINA + ELECTRICITATE',
                           'HIBRID BENZINA', 'HIBRID MOTORINA']

    # Clasificăm vehiculele
    df['TIP_PROPULSIE'] = df['VALUE_NAME'].apply(lambda x:
        'ELECTRIC' if str(x).upper().strip() in [c.upper() for c in combustibili_electrici]
        else ('HIBRID' if any(h.upper() in str(x).upper() for h in ['ELECTRIC', 'HIBRID'])
        else 'COMBUSTIBIL'))

    propulsie_stats = df.groupby('TIP_PROPULSIE')['TOTAL_VEHICULE'].sum().sort_values(ascending=False)

    print(f"\n{'Tip Propulsie':<20} {'Total':>15} {'Procent':>10}")
    print("-" * 47)
    for tip, total in propulsie_stats.items():
        procent = (total / total_national) * 100
        print(f"{tip:<20} {total:>15,} {procent:>9.2f}%".replace(",", "."))

    # Detalii pe tipuri de combustibil
    print("\n--- Detalii pe tipuri de combustibil ---")
    combustibil_stats = df.groupby('VALUE_NAME')['TOTAL_VEHICULE'].sum().sort_values(ascending=False)
    print(f"\n{'Tip Combustibil':<30} {'Total':>15} {'Procent':>10}")
    print("-" * 57)
    for comb, total in combustibil_stats.items():
        procent = (total / total_national) * 100
        print(f"{str(comb):<30} {total:>15,} {procent:>9.2f}%".replace(",", "."))

    # 4. MODELE DE MAȘINI CELE MAI POPULARE
    print("\n" + "=" * 70)
    print("4. TOP 30 MARCI DE VEHICULE CELE MAI POPULARE")
    print("=" * 70)

    marci_populare = df.groupby('MARCA')['TOTAL_VEHICULE'].sum().sort_values(ascending=False)
    print(f"\n{'Loc':<5} {'Marca':<25} {'Total':>15} {'Procent':>10}")
    print("-" * 57)
    for i, (marca, total) in enumerate(marci_populare.head(30).items(), 1):
        procent = (total / total_national) * 100
        print(f"{i:<5} {marca:<25} {total:>15,} {procent:>9.2f}%".replace(",", "."))

    # 5. TOP MODELE (MARCA + DESCRIERE COMERCIALĂ)
    print("\n" + "=" * 70)
    print("5. TOP 30 MODELE DE VEHICULE (Marca + Model)")
    print("=" * 70)

    # Combinăm marca cu descrierea comercială
    df['MODEL_COMPLET'] = df.apply(
        lambda row: f"{row['MARCA']} {row['DESCRIERE_COMERCIALA']}"
        if pd.notna(row['DESCRIERE_COMERCIALA']) and str(row['DESCRIERE_COMERCIALA']).strip()
        else str(row['MARCA']),
        axis=1
    )

    modele_populare = df.groupby('MODEL_COMPLET')['TOTAL_VEHICULE'].sum().sort_values(ascending=False)
    print(f"\n{'Loc':<5} {'Model':<40} {'Total':>12} {'Procent':>10}")
    print("-" * 69)
    for i, (model, total) in enumerate(modele_populare.head(30).items(), 1):
        procent = (total / total_national) * 100
        model_display = model[:38] + '..' if len(model) > 40 else model
        print(f"{i:<5} {model_display:<40} {total:>12,} {procent:>9.2f}%".replace(",", "."))

    # 6. STATISTICI PE CATEGORII DE VEHICULE
    print("\n" + "=" * 70)
    print("6. VEHICULE PE CATEGORII")
    print("=" * 70)

    categorii = df.groupby('CATEGORIE_NATIONALA')['TOTAL_VEHICULE'].sum().sort_values(ascending=False)
    print(f"\n{'Categorie':<30} {'Total':>15} {'Procent':>10}")
    print("-" * 57)
    for cat, total in categorii.items():
        procent = (total / total_national) * 100
        print(f"{cat:<30} {total:>15,} {procent:>9.2f}%".replace(",", "."))

    # 7. TOP MĂRCI PE JUDEȚE MARI
    print("\n" + "=" * 70)
    print("7. TOP 5 MARCI IN CELE MAI MARI 5 JUDETE")
    print("=" * 70)

    top_judete = vehicule_judete.head(5).index.tolist()
    for judet in top_judete:
        print(f"\n--- {judet} ---")
        df_judet = df[df['JUDET'] == judet]
        marci_judet = df_judet.groupby('MARCA')['TOTAL_VEHICULE'].sum().sort_values(ascending=False)
        for i, (marca, total) in enumerate(marci_judet.head(5).items(), 1):
            print(f"  {i}. {marca}: {total:,}".replace(",", "."))

    # 8. VEHICULE ELECTRICE PE JUDEȚE
    print("\n" + "=" * 70)
    print("8. TOP 10 JUDETE CU VEHICULE ELECTRICE/HIBRIDE")
    print("=" * 70)

    df_electric = df[df['TIP_PROPULSIE'].isin(['ELECTRIC', 'HIBRID'])]
    electric_judete = df_electric.groupby('JUDET')['TOTAL_VEHICULE'].sum().sort_values(ascending=False)

    print(f"\n{'Județ':<20} {'Electrice/Hibride':>18}")
    print("-" * 40)
    for judet, total in electric_judete.head(10).items():
        print(f"{judet:<20} {total:>18,}".replace(",", "."))

    print("\n" + "=" * 70)
    print("ANALIZA COMPLETA!")
    print("=" * 70)

if __name__ == "__main__":
    main()
