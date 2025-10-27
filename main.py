class Paka():
    def __init__(self, adresats, svars, izmers):
        self.adresats = adresats
        if svars < 0:
            print("❌ Svars nav negatīvs, tas tika nomainīts uz pozitīvu ❌")
            self.svars = -svars
        else:
            self.svars = svars
        self.izmers = izmers
    
    def aprekinat_cenu(self):
        if self.izmers == "S":
            cena = 2
        if self.izmers == "M":
            cena = 4
        if self.izmers == "L":
            cena = 6
        
        if isinstance(self, TrauslsSutijums):
            cena += self.iepakojuma_maksa
        elif isinstance(self, VertigsSutijums):
            cena += self.vertiba
        return cena
    
    def __str__(self):
        return f"adresāts:: {self.adresats}, svars: {self.svars}kg, izmērs: {self.izmers}"

    def __lt__(self, other):
        return self.aprekinat_cenu() < other.aprekinat_cenu()


class ParastsSutijums(Paka):
    def __str__(self):
        return f"adresāts: {self.adresats}, izmērs: {self.izmers}, svars: {self.svars}kg"


class TrauslsSutijums(Paka):
    def __init__(self, adresats, svars, izmers, iepakojuma_maksa):
        super().__init__(adresats, svars, izmers)
        self.iepakojuma_maksa = iepakojuma_maksa

    def __str__(self):
        return f"adresāts: {self.adresats}, izmērs: {self.izmers}, svars: {self.svars}kg, iepakojums: {self.iepakojuma_maksa}€"


class VertigsSutijums(Paka):
    def __init__(self, adresats, svars, izmers, vertiba):
        super().__init__(adresats, svars, izmers)
        self.vertiba = vertiba

class Pakomats():
    def __init__(self):
        self.sutijumi = []

    def pievienot_sutijumu(self, sutijums):
        self.sutijumi.append(sutijums)

    def aprekina_kopējo_cenu(self):
        kopeja_cena = 0
        for sutijums in self.sutijumi:
            cena = sutijums.aprekinat_cenu()
            kopeja_cena += cena
        return kopeja_cena
    
    def paradit_visus(self):
        for sutijums in self.sutijumi:
            print(sutijums)
    
    def trauslie_sutijumi(self):
        for sutijums in self.sutijumi:
            if isinstance(sutijums, TrauslsSutijums):
                print(f'⚠️ Trausls sūtījums: {sutijums}⚠️')


pakomats = Pakomats()

s1 = ParastsSutijums("Jānis Bērziņš", -2.5, "M")
s2 = TrauslsSutijums("Anna Kalniņa", 1.0, "S", 2.0)
s3 = VertigsSutijums("Pēteris Ozols", 0.8, "L", 300)

pakomats.pievienot_sutijumu(s1)
pakomats.pievienot_sutijumu(s2)
pakomats.pievienot_sutijumu(s3)

pakomats.paradit_visus()
print("💶Kopējā cena--", pakomats.aprekina_kopējo_cenu(), "€💶")

pakomats.trauslie_sutijumi()
print("s1 leilāks par s2:", s1 < s2)  # False
print("s2 leilāks par s3:", s2 < s3)  # True
