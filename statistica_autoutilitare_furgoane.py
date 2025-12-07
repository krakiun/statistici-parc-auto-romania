#!/usr/bin/env python3
"""
Script pentru statistici autoutilitare și furgoane (microbuz) pe județe și național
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

    # Filtrăm doar rândurile care au model specificat
    df = df[df['DESCRIERE_COMERCIALA'].notna() & (df['DESCRIERE_COMERCIALA'].str.strip() != '')].copy()
    df['MODEL'] = df['MARCA'] + ' ' + df['DESCRIERE_COMERCIALA']

    # Creăm foldere pentru output
    os.makedirs('statistici_autoutilitare', exist_ok=True)
    os.makedirs('statistici_furgoane', exist_ok=True)

    # Lista județelor
    judete = sorted(df['JUDET'].unique())

    # ==================== AUTOUTILITARE ====================
    print("=" * 70)
    print("STATISTICI AUTOUTILITARE")
    print("=" * 70)

    df_autoutilitare = df[df['CATEGORIE_NATIONALA'] == 'AUTOUTILITARA']

    # National - Top 20 Autoutilitare
    modele_auto_nat = df_autoutilitare.groupby('MODEL')['TOTAL_VEHICULE'].sum().sort_values(ascending=False)
    total_autoutilitare = modele_auto_nat.sum()

    # Export CSV național
    export_nat = modele_auto_nat.reset_index()
    export_nat.columns = ['MODEL', 'TOTAL_EXEMPLARE']
    export_nat['PROCENT'] = (export_nat['TOTAL_EXEMPLARE'] / total_autoutilitare * 100).round(2)
    export_nat.insert(0, 'NR', range(1, len(export_nat) + 1))
    export_nat.to_csv('statistici_autoutilitare/national_autoutilitare.csv', index=False, encoding='utf-8-sig')

    # Grafic național autoutilitare
    top20_auto = modele_auto_nat.head(20)
    fig, ax = plt.subplots(figsize=(14, 10))
    top20_reversed = top20_auto.iloc[::-1]
    colors = plt.cm.Oranges([(i + 5) / 25 for i in range(len(top20_reversed))])
    bars = ax.barh(range(len(top20_reversed)), top20_reversed.values, color=colors)
    for i, val in enumerate(top20_reversed.values):
        procent = (val / total_autoutilitare) * 100
        ax.text(val + max(top20_reversed.values) * 0.01, i,
                f'{val:,} ({procent:.1f}%)'.replace(',', '.'),
                va='center', fontsize=10, fontweight='bold')
    ax.set_yticks(range(len(top20_reversed)))
    ax.set_yticklabels(top20_reversed.index, fontsize=10)
    ax.set_xlabel('Număr Exemplare', fontsize=12, fontweight='bold')
    ax.set_title(f'Top 20 Autoutilitare în România\nTotal: {total_autoutilitare:,} vehicule'.replace(',', '.'),
                 fontsize=16, fontweight='bold', pad=20)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    plt.tight_layout()
    plt.savefig('statistici_autoutilitare/national_top20_autoutilitare.png', dpi=150, bbox_inches='tight', facecolor='white')
    plt.close()

    print(f"Total autoutilitare în România: {total_autoutilitare:,}".replace(",", "."))

    # Per județ - Autoutilitare
    for judet in judete:
        df_judet = df_autoutilitare[df_autoutilitare['JUDET'] == judet]
        modele = df_judet.groupby('MODEL')['TOTAL_VEHICULE'].sum().sort_values(ascending=False)
        total_judet = modele.sum()

        if total_judet > 0:
            export_df = modele.reset_index()
            export_df.columns = ['MODEL', 'TOTAL_EXEMPLARE']
            export_df['PROCENT'] = (export_df['TOTAL_EXEMPLARE'] / total_judet * 100).round(2)
            export_df.insert(0, 'NR', range(1, len(export_df) + 1))
            filename = f"statistici_autoutilitare/{judet.lower().replace(' ', '_')}_autoutilitare.csv"
            export_df.to_csv(filename, index=False, encoding='utf-8-sig')

    print(f"Fișiere salvate în: statistici_autoutilitare/")

    # ==================== FURGOANE (MICROBUZ) ====================
    print("\n" + "=" * 70)
    print("STATISTICI FURGOANE / MICROBUZE")
    print("=" * 70)

    # Includem MICROBUZ și modelele tipice de furgoane din AUTOUTILITARA
    df_furgoane = df[df['CATEGORIE_NATIONALA'].isin(['MICROBUZ'])]

    # National - Top 20 Furgoane
    modele_furg_nat = df_furgoane.groupby('MODEL')['TOTAL_VEHICULE'].sum().sort_values(ascending=False)
    total_furgoane = modele_furg_nat.sum()

    if total_furgoane > 0:
        # Export CSV național
        export_nat = modele_furg_nat.reset_index()
        export_nat.columns = ['MODEL', 'TOTAL_EXEMPLARE']
        export_nat['PROCENT'] = (export_nat['TOTAL_EXEMPLARE'] / total_furgoane * 100).round(2)
        export_nat.insert(0, 'NR', range(1, len(export_nat) + 1))
        export_nat.to_csv('statistici_furgoane/national_furgoane.csv', index=False, encoding='utf-8-sig')

        # Grafic național furgoane
        top20_furg = modele_furg_nat.head(20)
        fig, ax = plt.subplots(figsize=(14, 10))
        top20_reversed = top20_furg.iloc[::-1]
        colors = plt.cm.Purples([(i + 5) / 25 for i in range(len(top20_reversed))])
        bars = ax.barh(range(len(top20_reversed)), top20_reversed.values, color=colors)
        for i, val in enumerate(top20_reversed.values):
            procent = (val / total_furgoane) * 100
            ax.text(val + max(top20_reversed.values) * 0.01, i,
                    f'{val:,} ({procent:.1f}%)'.replace(',', '.'),
                    va='center', fontsize=10, fontweight='bold')
        ax.set_yticks(range(len(top20_reversed)))
        ax.set_yticklabels(top20_reversed.index, fontsize=10)
        ax.set_xlabel('Număr Exemplare', fontsize=12, fontweight='bold')
        ax.set_title(f'Top 20 Furgoane/Microbuze în România\nTotal: {total_furgoane:,} vehicule'.replace(',', '.'),
                     fontsize=16, fontweight='bold', pad=20)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        plt.tight_layout()
        plt.savefig('statistici_furgoane/national_top20_furgoane.png', dpi=150, bbox_inches='tight', facecolor='white')
        plt.close()

        print(f"Total furgoane/microbuze în România: {total_furgoane:,}".replace(",", "."))

        # Per județ - Furgoane
        for judet in judete:
            df_judet = df_furgoane[df_furgoane['JUDET'] == judet]
            modele = df_judet.groupby('MODEL')['TOTAL_VEHICULE'].sum().sort_values(ascending=False)
            total_judet = modele.sum()

            if total_judet > 0:
                export_df = modele.reset_index()
                export_df.columns = ['MODEL', 'TOTAL_EXEMPLARE']
                export_df['PROCENT'] = (export_df['TOTAL_EXEMPLARE'] / total_judet * 100).round(2)
                export_df.insert(0, 'NR', range(1, len(export_df) + 1))
                filename = f"statistici_furgoane/{judet.lower().replace(' ', '_')}_furgoane.csv"
                export_df.to_csv(filename, index=False, encoding='utf-8-sig')

        print(f"Fișiere salvate în: statistici_furgoane/")
    else:
        print("Nu s-au găsit date pentru categoria MICROBUZ")

    print("\n" + "=" * 70)
    print("STATISTICI COMPLETE!")
    print("=" * 70)

if __name__ == "__main__":
    main()
