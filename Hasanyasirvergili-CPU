from float8 import Float8, FloatOverflow

class CPU:
    def __init__(self, bellek, baslangic=0):
        self.bellek = bellek
        self.yazmaclar = [0] * 16
        self.registers = self.yazmaclar
        self.pc = baslangic & 255
        self.ir = 0
        self.durduruldu = False
        self.durdurma_nedeni = None
        self.adim_sayisi = 0
        self.cikti = []
        self.iz_kaydi = []
        self.tasma_olaylari = []
        self.MAX_STEPS = 1000

    @staticmethod
    def signed(deger):
        deger &= 255
        if deger & 128:
            return deger - 256
        return deger

    @staticmethod
    def disassemble(komut):
        islem_kodu = (komut >> 12) & 15
        yazmac = (komut >> 8) & 15
        x = (komut >> 4) & 15
        y = komut & 15

        if islem_kodu == 1:
            return f"LOAD R{yazmac:X}, [{x:X}{y:X}]"
        if islem_kodu == 2:
            return f"LOADI R{yazmac:X}, {x:X}{y:X}"
        if islem_kodu == 3:
            return f"STORE [{x:X}{y:X}], R{yazmac:X}"
        if islem_kodu == 4:
            return f"MOVE R{y:X} <- R{x:X}"
        if islem_kodu == 5:
            return f"ADD R{yazmac:X} <- R{x:X} + R{y:X}"
        if islem_kodu == 6:
            return f"FLOAT ADD R{yazmac:X} <- R{x:X} + R{y:X}"
        if islem_kodu == 7:
            return f"OR R{yazmac:X} <- R{x:X} | R{y:X}"
        if islem_kodu == 8:
            return f"AND R{yazmac:X} <- R{x:X} & R{y:X}"
        if islem_kodu == 9:
            return f"XOR R{yazmac:X} <- R{x:X} ^ R{y:X}"
        if islem_kodu == 10:
            return f"ROTATE RIGHT R{yazmac:X}, {y:X}"
        if islem_kodu == 11:
            return f"BRANCH R{yazmac:X} == R0, {x:X}{y:X}"
        if islem_kodu == 12:
            return "HALT"
        if islem_kodu == 13:
            return f"LOAD INDIRECT R{yazmac:X}, [R{y:X}]"
        if islem_kodu == 14:
            return f"STORE INDIRECT [R{y:X}], R{yazmac:X}"
        if islem_kodu == 15:
            return f"PRINT R{yazmac:X}, MODE {y:X}"
        return "INVALID INSTRUCTION"

    def fetch(self):
        self.ir = self.bellek.read_instruction(self.pc)
        self.pc = (self.pc + 2) & 255
        return self.ir

    def execute(self, komut, komut_adresi):
        islem_kodu = (komut >> 12) & 15
        yazmac = (komut >> 8) & 15
        x = (komut >> 4) & 15
        y = komut & 15

        onceki_yazmaclar = self.yazmaclar.copy()
        onceki_pc = self.pc
        tasma = False
        aciklama = self.disassemble(komut)

        try:
            if islem_kodu == 0:
                self.durduruldu = True
                self.durdurma_nedeni = (
                    f"INVALID INSTRUCTION at PC={komut_adresi:02X}"
                )

            elif islem_kodu == 1:
                adres = (x << 4) | y
                self.yazmaclar[yazmac] = self.bellek.read(adres)

            elif islem_kodu == 2:
                self.yazmaclar[yazmac] = (x << 4) | y

            elif islem_kodu == 3:
                adres = (x << 4) | y
                self.bellek.write(adres, self.yazmaclar[yazmac])

            elif islem_kodu == 4:
                if yazmac != 0:
                    self.gecersiz_komut(komut_adresi)
                else:
                    self.yazmaclar[y] = self.yazmaclar[x]

            elif islem_kodu == 5:
                toplam = (
                    self.signed(self.yazmaclar[x])
                    + self.signed(self.yazmaclar[y])
                )
                tasma = not (-128 <= toplam <= 127)
                self.yazmaclar[yazmac] = toplam & 255

                if tasma:
                    self.tasma_olaylari.append(
                        f"INTEGER OVERFLOW at PC={komut_adresi:02X}"
                    )

            elif islem_kodu == 6:
                self.yazmaclar[yazmac] = Float8.add(
                    self.yazmaclar[x],
                    self.yazmaclar[y]
                )

            elif islem_kodu == 7:
                self.yazmaclar[yazmac] = (
                    self.yazmaclar[x] | self.yazmaclar[y]
                )

            elif islem_kodu == 8:
                self.yazmaclar[yazmac] = (
                    self.yazmaclar[x] & self.yazmaclar[y]
                )

            elif islem_kodu == 9:
                self.yazmaclar[yazmac] = (
                    self.yazmaclar[x] ^ self.yazmaclar[y]
                )

            elif islem_kodu == 10:
                if x != 0:
                    self.gecersiz_komut(komut_adresi)
                else:
                    miktar = y % 8
                    deger = self.yazmaclar[yazmac]

                    if miktar:
                        self.yazmaclar[yazmac] = (
                            (deger >> miktar)
                            | (deger << (8 - miktar))
                        ) & 255

            elif islem_kodu == 11:
                if self.yazmaclar[yazmac] == self.yazmaclar[0]:
                    self.pc = (x << 4) | y

            elif islem_kodu == 12:
                self.durduruldu = True
                self.durdurma_nedeni = (
                    f"HALT at PC={komut_adresi:02X}"
                )

            elif islem_kodu == 13:
                if x != 0:
                    self.gecersiz_komut(komut_adresi)
                else:
                    adres = self.yazmaclar[y]
                    self.yazmaclar[yazmac] = self.bellek.read(adres)

            elif islem_kodu == 14:
                if x != 0:
                    self.gecersiz_komut(komut_adresi)
                else:
                    adres = self.yazmaclar[y]
                    self.bellek.write(adres, self.yazmaclar[yazmac])

            elif islem_kodu == 15:
                if x != 0 or y > 3:
                    self.gecersiz_komut(komut_adresi)
                else:
                    deger = self.yazmaclar[yazmac]

                    if y == 0:
                        cikti = f"{deger:02X}"
                    elif y == 1:
                        cikti = str(self.signed(deger))
                    elif y == 2:
                        cikti = chr(deger)
                    else:
                        cikti = Float8.format(deger)

                    self.cikti.append(cikti)

        except FloatOverflow:
            self.durduruldu = True
            self.durdurma_nedeni = (
                f"FLOAT OVERFLOW at PC={komut_adresi:02X}"
            )

        except (ValueError, IndexError) as hata:
            self.durduruldu = True
            self.durdurma_nedeni = (
                f"EXECUTION ERROR at PC={komut_adresi:02X}: {hata}"
            )

        degisen_yazmaclar = {}

        for sira, (eski, yeni) in enumerate(
            zip(onceki_yazmaclar, self.yazmaclar)
        ):
            if eski != yeni:
                degisen_yazmaclar[f"R{sira:X}"] = (
                    f"{eski:02X} -> {yeni:02X}"
                )

        self.iz_kaydi.append({
            "step": self.adim_sayisi,
            "pc": komut_adresi,
            "ir": komut,
            "instruction": aciklama,
            "registers": degisen_yazmaclar,
            "pc_change": f"{onceki_pc:02X} -> {self.pc:02X}",
            "overflow": tasma
        })

    def gecersiz_komut(self, adres):
        self.durduruldu = True
        self.durdurma_nedeni = (
            f"INVALID INSTRUCTION at PC={adres:02X}"
        )

    def run(self):
        while not self.durduruldu:
            if self.adim_sayisi >= self.MAX_STEPS:
                self.durduruldu = True
                self.durdurma_nedeni = "STEP LIMIT REACHED"
                break

            komut_adresi = self.pc

            try:
                komut = self.fetch()
            except ValueError as hata:
                self.durduruldu = True
                self.durdurma_nedeni = (
                    f"MEMORY ERROR at PC={komut_adresi:02X}: {hata}"
                )
                break

            self.adim_sayisi += 1
            self.execute(komut, komut_adresi)

        return self.durdurma_nedeni

    def format_trace(self):
        satirlar = []

        for kayit in self.iz_kaydi:
            satirlar.append(
                f"STEP {kayit['step']:04d} | "
                f"PC={kayit['pc']:02X} | "
                f"IR={kayit['ir']:04X} | "
                f"{kayit['instruction']}"
            )

            if kayit["registers"]:
                for yazmac, degisim in kayit["registers"].items():
                    satirlar.append(
                        f"    {yazmac}: {degisim}"
                    )
            else:
                satirlar.append("    Yazmaçlar değişmedi")

            satirlar.append(
                f"    PC: {kayit['pc_change']}"
            )

            if kayit["overflow"]:
                satirlar.append("    INTEGER OVERFLOW")

        return "\n".join(satirlar)

    def format_final_state(self):
        satirlar = [
            f"STOP REASON: {self.durdurma_nedeni}",
            f"PC: {self.pc:02X}",
            "",
            "REGISTERS:"
        ]

        for sira, deger in enumerate(self.yazmaclar):
            satirlar.append(
                f"R{sira:X} = {deger:02X}"
            )

        satirlar.append("")
        satirlar.append("CHANGED MEMORY:")

        degisen_hucreler = self.bellek.changed_cells()

        if not degisen_hucreler:
            satirlar.append("None")
        else:
            for adres, deger in degisen_hucreler.items():
                eski_deger = self.bellek.baslangic_durumu[adres]
                satirlar.append(
                    f"{adres:02X}: {eski_deger:02X} -> {deger:02X}"
                )

        if self.tasma_olaylari:
            satirlar.append("")
            satirlar.append("OVERFLOW EVENTS:")
            satirlar.extend(self.tasma_olaylari)

        return "\n".join(satirlar)
