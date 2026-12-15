import os
import subprocess

# Test giriş dosyaları ve beklenen çıktı dosyaları eşleştirmesi
test_senaryolari = [
    ("tests/A_bellek.txt", "tests/A_beklenen.txt"),
    ("tests/B_dongu.txt", "tests/B_dongu_beklenen.txt"),
    ("tests/B_overflow.txt", "tests/B_overflow_beklenen.txt"),
    ("tests/C_farkli_usler.txt", "tests/C_farkli_usler_beklenen.txt"),
    ("tests/C_tasma.txt", "tests/C_tasma_beklenen.txt"),
]

print("--- VOLE SIMULATOR TEST SONUÇLARI ---\n")

for giris_dosyasi, beklenen_dosya in test_senaryolari:
    if not os.path.exists(giris_dosyasi):
        print(f"[ATLANDI] {giris_dosyasi} bulunamadı. Dosya adını kontrol edin.")
        continue

    # vole.py'nin komut satırından dosya adı aldığını varsayar: python vole.py <dosya>
    sonuc = subprocess.run(
        ["python", "vole.py", giris_dosyasi],
        capture_output=True,
        text=True
    )
    
    gercek_cikti = sonuc.stdout.strip()
    
    with open(beklenen_dosya, "r", encoding="utf-8") as f:
        beklenen_cikti = f.read().strip()

    if gercek_cikti == beklenen_cikti:
        print(f"✅ BAŞARILI: {giris_dosyasi}")
    else:
        print(f"❌ HATALI: {giris_dosyasi}")
        print(f"   Beklenen:\n{beklenen_cikti}")
        print(f"   Üretilen:\n{gercek_cikti}\n")
