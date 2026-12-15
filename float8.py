class Float8Error(Exception):
    pass


class FloatOverflow(Float8Error):
    pass


class Float8:

    US_BASI = 4
    EN_KUCUK_US = -4
    EN_BUYUK_US = 3


    @staticmethod
    def decode_parts(deger):
        deger &= 255

        isaret = (deger >> 7) & 1
        us_bitleri = (deger >> 4) & 7
        mantissa = deger & 15

        us = us_bitleri - Float8.US_BASI

        return isaret, us, mantissa

 
    @staticmethod
    def encode(isaret, us, mantissa):

        if mantissa == 0:
            return 0

     
        while mantissa >= 16:
            mantissa >>= 1
            us += 1

        while mantissa < 8:
            mantissa <<= 1
            us -= 1

        
        if us > Float8.EN_BUYUK_US:
            raise FloatOverflow("FLOAT OVERFLOW")

        if us < Float8.EN_KUCUK_US:
            return 0

        us_bitleri = us + Float8.US_BASI

        return (
            ((isaret & 1) << 7)
            | ((us_bitleri & 7) << 4)
            | (mantissa & 15)
        )

    
    @staticmethod
    def add(sayi1, sayi2):

        isaret1, us1, mantissa1 = Float8.decode_parts(sayi1)
        isaret2, us2, mantissa2 = Float8.decode_parts(sayi2)

        
        if mantissa1 == 0:
            return sayi2 & 255

        if mantissa2 == 0:
            return sayi1 & 255

        
        ortak_us = max(us1, us2)

        mantissa1 >>= ortak_us - us1
        mantissa2 >>= ortak_us - us2

    
        if isaret1:
            mantissa1 = -mantissa1

        if isaret2:
            mantissa2 = -mantissa2

        
        toplam = mantissa1 + mantissa2

        
        if toplam == 0:
            return 0

   
        sonuc_isareti = 1 if toplam < 0 else 0

        sonuc_mantissa = abs(toplam)

        
        return Float8.encode(
            sonuc_isareti,
            ortak_us,
            sonuc_mantissa
        )

    
 
    @staticmethod
    def to_float(deger):

        isaret, us, mantissa = Float8.decode_parts(deger)

        if mantissa == 0:
            return 0.0

        sonuc = (mantissa / 16.0) * (2.0 ** us)

        if isaret:
            sonuc = -sonuc

        return sonuc

    
    @staticmethod
    def from_integer(sayi):

        if sayi == 0:
            return 0

        isaret = 1 if sayi < 0 else 0

        return Float8.encode(
            isaret,
            4,
            abs(sayi) * 8
        )

    
    @staticmethod
    def format(deger):
        return f"{Float8.to_float(deger):.6f}"
