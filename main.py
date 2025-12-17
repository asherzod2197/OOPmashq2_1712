# 27
class Mahsulot:
    def __init__(self, nom, narx):
        self.nom = nom
        self.narx = narx


class Supermarket:
    def __init__(self):
        self.mahsulotlar = []

    def mahsulot_qosh(self, mahsulot):
        self.mahsulotlar.append(mahsulot)

    def arzon_mahsulot(self):
        return min(self.mahsulotlar, key=lambda m: m.narx)


m1 = Mahsulot("Non", 3000)
m2 = Mahsulot("Sut", 8000)
m3 = Mahsulot("Yog'", 15000)

market = Supermarket()
market.mahsulot_qosh(m1)
market.mahsulot_qosh(m2)
market.mahsulot_qosh(m3)

arzon = market.arzon_mahsulot()
print(arzon.nom, arzon.narx)



# 28
class Televizor:
    def __init__(self, brend, ovoz, kanal):
        self.brend = brend
        self.ovoz = ovoz
        self.kanal = kanal

    def ovoz_oshir(self):
        self.ovoz += 1

    def kanal_ozgartir(self, yangi_kanal):
        self.kanal = yangi_kanal


tv = Televizor("Samsung", 10, 5)

tv.ovoz_oshir()
tv.kanal_ozgartir(8)

print(tv.brend, tv.ovoz, tv.kanal)

