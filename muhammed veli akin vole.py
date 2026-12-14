import argparse
import sys

from memory import Memory
from cpu import CPU


def argumanlari_al():
    parser = argparse.ArgumentParser(
        description="Vole Makinesi Simülatörü"
    )

    parser.add_argument(
        "program",
        type=str,
        help="Çalıştırılacak program dosyasının adı"
    )

    parser.add_argument(
        "--trace",
        action="store_true",
        help="Komutların çalışma adımlarını gösterir"
    )

    parser.add_argument(
        "--start",
        type=str,
        default="00",
        help="Programın başlangıç adresini belirler"
    )

    return parser.parse_args()


def baslangic_adresini_dogrula(adres):
    if len(adres) != 2:
        raise ValueError(
            "Başlangıç adresi 2 hexadecimal basamak olmalıdır."
        )

    try:
        sayisal_adres = int(adres, 16)
    except ValueError:
        raise ValueError(
            "Başlangıç adresi geçerli bir hexadecimal değer olmalıdır."
        )

    if not 0 <= sayisal_adres <= 255:
        raise ValueError(
            "Başlangıç adresi 00-FF arasında olmalıdır."
        )

    return sayisal_adres


def ciktilari_yazdir(islemci):
    print("\nOUTPUT")
    print("-" * 40)

    if not islemci.outputs:
        print("Program herhangi bir çıktı üretmedi.")
        return

    for cikti in islemci.outputs:
        print(cikti)


def trace_yazdir(islemci):
    print("\nTRACE")
    print("-" * 80)
