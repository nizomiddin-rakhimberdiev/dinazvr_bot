# OOP - Object oriented programming - Obyektga yo'naltirilgan dasturlash
# Inheritence - Vorislik, Meros olish
# Polymorfizm - Ota classdagi metodni qayta yozish
# DRY - Don't repeat yourself

class Gun: # super class, ota klass
    def __init__(self, nomi, rangi, yoshi, turi):
        self.nom = nomi
        self.rang = rangi
        self.yosh = yoshi
        self.tur = turi

    def info(self):
        print(f"Nomi: {self.nom}, Rangi: {self.rang}, Yoshi: {self.yosh}, Turi: {self.tur}")
    
    def otish(self):
        print("20% jon oladi")

hayvon1 = Hayvon('Kuchuk', 'Oq', 30, 'Uy hayvoni')
hayvon1.info()

class Qush(Hayvon):
    def __init__(self, nomi, rangi, yoshi, turi, uchish_tezligi):
        super().__init__(nomi, rangi, yoshi, turi)
        self.uchish_tezligi = uchish_tezligi

    def info(self):
        print(f"Nomi: {self.nom}, Rangi: {self.rang}, Yoshi: {self.yosh}, Turi: {self.tur}, Uchish tezligi: {self.uchish_tezligi}")

qush1 = Qush("Burgut", 'Qora', 12, 'Qush', 180)
qush1.info()

# Vazifa: Gun nomli ota klass yaratilsin unda nom, rang, baza, code nomli atributlari bo'lsin. otish degan metod bo'lsin shu funksiya chaqirilganda, 1 ta o'q nechi foiz jon olishi yozilsin.    3ta yangi meros klass bilan avtomatlar yaratilsin, va ularni qo'shimcha parametrlari bo'lsin

    