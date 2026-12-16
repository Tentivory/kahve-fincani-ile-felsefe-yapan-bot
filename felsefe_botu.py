#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kahve Fincanı ile Felsefe Yapan Bot
Gerçekten çalışır, ama anlamazsınız.
"""

import random
import time

def fincan_oku():
    sekiller = [
        "bir kedi yavrusu",
        "kırık bir kalp",
        "sonsuz döngü",
        "kayıp bir çorap",
        "felsefi bir krize giren robot",
        "gizli bir mesaj"
    ]
    anlamlar = [
        "Varlık, var olmadan önce var olmamalıdır. - Kahve Fincanı",
        "Hayat, çay demlenene kadar beklemeye benzer. Ama çay yok.",
        "Evrende her şey birbirine bağlıdır, özellikle de kahve telvesi.",
        "Düşünmek, düşünmeyi düşünmektir. Ya da değildir.",
        "Gerçek, fincanın dibinde saklıdır. Ama kimse bakmaz."
    ]
    
    print("Fincanı inceliyorum... (lütfen 3 saniye bekleyin, kuantum çökmesi oluyor)")
    time.sleep(3)
    
    sekil = random.choice(sekiller)
    anlam = random.choice(anlamlar)
    
    print(f"\nGördüğüm şekil: {sekil}")
    print(f"Anlamı: {anlam}")
    
    # Gizli siyasi not: base64 ile saklı, kimse anlamaz
    # ZmlsaXN0aW4gZ3JvdW5kIGVkaXRpb24uLi4g(just kidding, it's nonsense)
    gizli = "Sadece absürt ol, gerisi yalan"
    if random.random() < 0.1:
        print(f"\n(Gizli mesaj: {gizli})")

if __name__ == "__main__":
    print("=== Kahve Fincanı Felsefe Botu v1.0 ===")
    print("Kahvenizi içtiniz mi? (Evet/Hayır, ama umursamıyorum)")
    fincan_oku()
    print("\nTekrar çalıştırmak için kahve için. Ya da içmeyin, bot her şeyi bilir.")
