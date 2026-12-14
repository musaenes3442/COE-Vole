import re

class Memory:

    def __init__(self):
        self.boyut = 256
        self.hucreler = [0] * self.boyut
        self.size = self.boyut
        self.cells = self.hucreler
        self.baslangic_durumu = self.hucreler.copy()

    def is_valid_address(self, adres):
        return isinstance(adres, int) and 0 <= adres < self.boyut

    def is_valid_value(self, deger):
        return isinstance(deger, int) and 0 <= deger <= 255

    def read(self, adres):
        if not self.is_valid_address(adres):
            raise ValueError("Invalid memory address")

        return self.hucreler[adres]

    def write(self, adres, deger):
        if not self.is_valid_address(adres):
            raise ValueError("Invalid memory address")

        if not self.is_valid_value(deger):
            raise ValueError("Invalid memory value")

        self.hucreler[adres] = deger

    def read_instruction(self, adres):
        ilk_bayt = self.read(adres)
        ikinci_bayt = self.read((adres + 1) % self.boyut)

        return (ilk_bayt << 8) | ikinci_bayt

    def write_instruction(self, adres, komut):
        if not self.is_valid_address(adres) or adres == self.boyut - 1:
            raise ValueError("Invalid instruction address")

        if not isinstance(komut, int) or not 0 <= komut <= 65535:
            raise ValueError("Invalid instruction value")

        self.write(adres, (komut >> 8) & 255)
        self.write(adres + 1, komut & 255)

    def reset(self):
        for i in range(self.boyut):
            self.hucreler[i] = 0

    def save_initial_state(self):
        self.baslangic_durumu = self.hucreler.copy()

    def changed_cells(self):
        degisen_hucreler = {}

        for adres in range(self.boyut):
            if self.hucreler[adres] != self.baslangic_durumu[adres]:
                degisen_hucreler[adres] = self.hucreler[adres]

        return degisen_hucreler

    def clear_changes(self):
        self.save_initial_state()

    def load_program(self, dosya_adi):
        hatalar = []
        yuklenecek_veriler = []

        try:
            with open(dosya_adi, "r", encoding="utf-8") as dosya:
                satirlar = dosya.readlines()

        except FileNotFoundError:
            raise FileNotFoundError(
                f"Program dosyası bulunamadı: {dosya_adi}"
            )

        except OSError as hata:
            raise OSError(
                f"Dosya okunamadı: {hata}"
            )

        desen = re.compile(
            r"^\s*([0-9A-Fa-f]{2})\s*:\s*"
            r"([0-9A-Fa-f]{2}|[0-9A-Fa-f]{4})"
            r"\s*(?:;.*)?$"
        )

        kullanilan_adresler = set()

        for satir_no, satir in enumerate(satirlar, start=1):
            satir = satir.strip()

            if not satir or satir.startswith(";"):
                continue

            eslesme = desen.fullmatch(satir)

            if not eslesme:
                hatalar.append(
                    f"Satır {satir_no}: Geçersiz satır biçimi"
                )
                continue

            baslangic_adresi = int(eslesme.group(1), 16)
            veri = eslesme.group(2)

            baytlar = [
                int(veri[i:i + 2], 16)
                for i in range(0, len(veri), 2)
            ]

            if baslangic_adresi + len(baytlar) > self.boyut:
                hatalar.append(
                    f"Satır {satir_no}: Bellek adresi sınır dışında"
                )
                continue

            yeni_adresler = list(
                range(
                    baslangic_adresi,
                    baslangic_adresi + len(baytlar)
                )
            )

            tekrarlar = [
                adres for adres in yeni_adresler
                if adres in kullanilan_adresler
            ]

            if tekrarlar:
                hatalar.append(
                    f"Satır {satir_no}: "
                    f"Tekrarlanan adres: "
                    f"{', '.join(f'{adres:02X}' for adres in tekrarlar)}"
                )
                continue

            for adres, bayt in zip(yeni_adresler, baytlar):
                kullanilan_adresler.add(adres)
                yuklenecek_veriler.append((adres, bayt))

        if hatalar:
            hata_mesaji = "PROGRAM YÜKLENEMEDİ:\n"
            hata_mesaji += "\n".join(hatalar)
            raise ValueError(hata_mesaji)

        for adres, bayt in yuklenecek_veriler:
            self.write(adres, bayt)

        self.save_initial_state()

        return len(yuklenecek_veriler)

    def dump(self):
        bellek_ciktisi = []

        for adres in range(self.boyut):
            bellek_ciktisi.append(
                f"{adres:02X}: {self.hucreler[adres]:02X}"
            )

        return "\n".join(bellek_ciktisi)

    def clear(self):
        self.reset()
        self.save_initial_state()
