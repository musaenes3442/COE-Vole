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
    if not islemci.trace_lines:
        print("Trace kaydı bulunamadı.")
        return

    for satir in islemci.trace_lines:
        print(satir)

def yazmaclari_yazdir(islemci):
    print("\nREGISTERS")
    print("-" * 40)

    for i in range(0, 16, 4):
        satir = []

        for j in range(i, i + 4):
            deger = islemci.registers[j]

            satir.append(
                f"R{j:X} = {deger:02X}"
            )

        print("   ".join(satir))

def bellegi_yazdir(bellek):
    print("\nCHANGED MEMORY")
    print("-" * 40)

    degisen_hucreler = bellek.changed_cells()

    if not degisen_hucreler:
        print("Değişen bellek hücresi bulunamadı.")
        return

    for adres, deger in sorted(degisen_hucreler.items()):
        print(
            f"Address: {adres:02X} | "
            f"Value: {deger:02X}"
        )
def son_durumu_yazdir(islemci, bellek):
    print("\nFINAL STATE")
    print("=" * 50)

    print(f"Stop Reason : {islemci.reason}")
    print(f"Final PC    : {islemci.pc:02X}")
    print(f"Last PC     : {islemci.halted_pc:02X}")
    print(f"Total Steps : {islemci.steps}")

    yazmaclari_yazdir(islemci)
    bellegi_yazdir(bellek)
   
    print("=" * 50)
    
def programi_calistir(program, baslangic, trace):
    bellek = Memory()

    try:
        yuklenen_bayt = bellek.load_program(program)

    except FileNotFoundError as hata:
        print(f"FILE ERROR: {hata}")
        return 1

    except ValueError as hata:
        print(f"\nPROGRAM VALIDATION ERROR:\n{hata}")
        return 1

    except OSError as hata:
        print(f"FILE ERROR: {hata}")
        return 1
    print("VOLE MACHINE SIMULATOR")
    print("=" * 50)
    print(f"Program       : {program}")
    print(f"Start Address : {baslangic:02X}")
    print(f"Loaded Bytes  : {yuklenen_bayt}")
    print(f"Trace Mode    : {'ON' if trace else 'OFF'}")
    try:
        islemci = CPU(
            memory=bellek,
            start=baslangic,
            step_limit=1000,
            trace=trace
        )
        islemci.run()
    except Exception as hata:
        print(f"\nEXECUTION ERROR: {hata}")
        return 1

    ciktilari_yazdir(islemci)
    if trace:
        trace_yazdir(islemci)
    son_durumu_yazdir(islemci, bellek)
  return 0
def main():
    argumanlar = argumanlari_al()

    try:
        baslangic = baslangic_adresini_dogrula(
            argumanlar.start
        )
 except ValueError as hata:
        print(f"ARGUMENT ERROR: {hata}")
        return 1
        
    return programi_calistir(
        program=argumanlar.program,
        baslangic=baslangic,
        trace=argumanlar.trace
    )
if __name__ == "__main__":
    sys.exit(main()).
