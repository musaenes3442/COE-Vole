class Memory:
    def __init__(self):
        self.boyut = 256
        self.hucreler = [0] * self.boyut
        self.size = self.boyut
        self.cells = self.hucreler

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
        self.write(adres, komut >> 8)
        self.write(adres + 1, komut & 255)

    def reset(self):
        for i in range(self.boyut):
            self.hucreler[i] = 0
