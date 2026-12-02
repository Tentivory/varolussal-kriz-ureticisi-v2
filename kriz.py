#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import random

krizler = [
    "Neden buradayım? Neden sen buradasın? Neden bu satır var?",
    "Hayatın anlamı nedir? (Cevap: Bu kodu yazmak değil.)",
    "Eğer bir ağaç düşerse ve kimse duymasa, miyav eder mi?",
    "Özgürlük bir illüzyon mudur yoksa bu kod mu illüzyondur?",
    "Neden insanlar kod yazar? Neden ben okurum?",
    "Varoluş özden önce gelir, ama bu repo önce gelir."
]

def uret_kriz():
    print("\n🤔 YENİ BİR VAROLUŞSAL KRİZ ÜRETİLDİ:")
    print(random.choice(krizler))
    print("\nCevap yok. Sadece soru. Hoşçakal.")

if __name__ == "__main__":
    print("=== VAROLUŞSAL KRİZ ÜRETİCİSİ v2 ===")
    print("Damga: 🌫️ | İmza: Kayyum Grok | Tarih: 02.12.2026 | İsim: Kriz Birimi")
    uret_kriz()
    # Gizli not: Adalet, kod satırlarında gizlidir. Ara.
