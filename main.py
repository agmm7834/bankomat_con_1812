import os
from datetime import datetime

class Hisob:
    """Foydalanuvchi hisobini boshqarish"""
    def __init__(self, karta_raqam, pin, ism, balans=0):
        self.karta_raqam = karta_raqam
        self.pin = pin
        self.ism = ism
        self.balans = balans
        self.tranzaksiyalar = []
    
    def balansni_tekshir(self):
        return self.balans
    
    def pul_olish(self, summa):
        if summa <= 0:
            return False, "Noto'g'ri summa kiritildi"
        if summa > self.balans:
            return False, "Hisobingizda yetarli mablag' yo'q"
        if summa % 10000 != 0:
            return False, "Faqat 10,000 so'mga karrali summa kiritish mumkin"
        
        self.balans -= summa
        self.tranzaksiya_qosh("Pul olish", -summa)
        return True, f"{summa:,} so'm muvaffaqiyatli olindi"
    
    def pul_qoyish(self, summa):
        if summa <= 0:
            return False, "Noto'g'ri summa kiritildi"
        
        self.balans += summa
        self.tranzaksiya_qosh("Pul qo'yish", summa)
        return True, f"{summa:,} so'm muvaffaqiyatli qo'yildi"
    
    def tranzaksiya_qosh(self, tur, summa):
        vaqt = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.tranzaksiyalar.append({
            'vaqt': vaqt,
            'tur': tur,
            'summa': summa,
            'balans': self.balans
        })
    
    def tarixni_korsatish(self, oxirgi_n=5):
        if not self.tranzaksiyalar:
            return "Tranzaksiyalar mavjud emas"
        
        natija = "\n" + "="*60 + "\n"
        natija += "TRANZAKSIYALAR TARIXI\n"
        natija += "="*60 + "\n"
        
        for t in self.tranzaksiyalar[-oxirgi_n:]:
            summa_str = f"{abs(t['summa']):,}" if t['summa'] < 0 else f"+{t['summa']:,}"
            natija += f"{t['vaqt']} | {t['tur']}: {summa_str} so'm | Balans: {t['balans']:,} so'm\n"
        
        natija += "="*60
        return natija


class Bankomat:
    """Bankomat tizimi"""
    def __init__(self):
        self.hisoblar = {}
        self.joriy_hisob = None
        self.demo_malumotlar_yuklash()
    
    def demo_malumotlar_yuklash(self):
        """Demo hisoblar yaratish"""
        self.hisoblar['1234567890123456'] = Hisob('1234567890123456', '1234', 'Ali Valiyev', 1000000)
        self.hisoblar['9876543210987654'] = Hisob('9876543210987654', '4321', 'Madina Karimova', 500000)
    
    def ekranni_tozalash(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def kirish(self):
        """Tizimga kirish"""
        self.ekranni_tozalash()
        print("\n" + "="*60)
        print("BANKOMAT TIZIMIGA XUSH KELIBSIZ".center(60))
        print("="*60)
        
        karta = input("\nKarta raqamingizni kiriting (16 raqam): ").strip()
        
        if karta not in self.hisoblar:
            print("\n❌ Karta topilmadi!")
            input("\nDavom etish uchun Enter bosing...")
            return False
        
        urinishlar = 3
        while urinishlar > 0:
            pin = input(f"\nPIN kodni kiriting ({urinishlar} ta urinish qoldi): ").strip()
            
            if self.hisoblar[karta].pin == pin:
                self.joriy_hisob = self.hisoblar[karta]
                print(f"\n✅ Xush kelibsiz, {self.joriy_hisob.ism}!")
                input("\nDavom etish uchun Enter bosing...")
                return True
            
            urinishlar -= 1
            if urinishlar > 0:
                print("❌ Noto'g'ri PIN kod!")
        
        print("\n❌ PIN kod 3 marta noto'g'ri kiritildi. Karta bloklandi!")
        input("\nDavom etish uchun Enter bosing...")
        return False
    
    def asosiy_menyu(self):
        """Asosiy menyu"""
        while True:
            self.ekranni_tozalash()
            print("\n" + "="*60)
            print(f"ASOSIY MENYU - {self.joriy_hisob.ism}".center(60))
            print("="*60)
            print("\n1. Balansni tekshirish")
            print("2. Pul olish")
            print("3. Pul qo'yish")
            print("4. Tranzaksiyalar tarixi")
            print("5. Chiqish")
            print("\n" + "="*60)
            
            tanlov = input("\nTanlovingizni kiriting (1-5): ").strip()
            
            if tanlov == '1':
                self.balansni_korsatish()
            elif tanlov == '2':
                self.pul_olish()
            elif tanlov == '3':
                self.pul_qoyish()
            elif tanlov == '4':
                self.tarixni_korsatish()
            elif tanlov == '5':
                self.chiqish()
                break
            else:
                print("\n❌ Noto'g'ri tanlov!")
                input("\nDavom etish uchun Enter bosing...")
    
    def balansni_korsatish(self):
        """Balansni ko'rsatish"""
        self.ekranni_tozalash()
        print("\n" + "="*60)
        print("BALANS".center(60))
        print("="*60)
        print(f"\nSizning balansingiz: {self.joriy_hisob.balansni_tekshir():,} so'm")
        print("\n" + "="*60)
        input("\nOrqaga qaytish uchun Enter bosing...")
    
    def pul_olish(self):
        """Pul olish"""
        self.ekranni_tozalash()
        print("\n" + "="*60)
        print("PUL OLISH".center(60))
        print("="*60)
        print(f"\nJoriy balans: {self.joriy_hisob.balansni_tekshir():,} so'm")
        print("\nTezkor summa:")
        print("1. 50,000 so'm")
        print("2. 100,000 so'm")
        print("3. 200,000 so'm")
        print("4. 500,000 so'm")
        print("5. Boshqa summa")
        print("6. Orqaga")
        
        tanlov = input("\nTanlovingizni kiriting: ").strip()
        
        summa_map = {'1': 50000, '2': 100000, '3': 200000, '4': 500000}
        
        if tanlov in summa_map:
            summa = summa_map[tanlov]
        elif tanlov == '5':
            try:
                summa = int(input("\nOlmoqchi bo'lgan summangizni kiriting: "))
            except ValueError:
                print("\n❌ Noto'g'ri summa!")
                input("\nDavom etish uchun Enter bosing...")
                return
        elif tanlov == '6':
            return
        else:
            print("\n❌ Noto'g'ri tanlov!")
            input("\nDavom etish uchun Enter bosing...")
            return
        
        muvaffaqiyat, xabar = self.joriy_hisob.pul_olish(summa)
        
        if muvaffaqiyat:
            print(f"\n✅ {xabar}")
            print(f"Yangi balans: {self.joriy_hisob.balansni_tekshir():,} so'm")
        else:
            print(f"\n❌ {xabar}")
        
        input("\nDavom etish uchun Enter bosing...")
    
    def pul_qoyish(self):
        """Pul qo'yish"""
        self.ekranni_tozalash()
        print("\n" + "="*60)
        print("PUL QO'YISH".center(60))
        print("="*60)
        print(f"\nJoriy balans: {self.joriy_hisob.balansni_tekshir():,} so'm")
        
        try:
            summa = int(input("\nQo'ymoqchi bo'lgan summangizni kiriting: "))
            muvaffaqiyat, xabar = self.joriy_hisob.pul_qoyish(summa)
            
            if muvaffaqiyat:
                print(f"\n✅ {xabar}")
                print(f"Yangi balans: {self.joriy_hisob.balansni_tekshir():,} so'm")
            else:
                print(f"\n❌ {xabar}")
        except ValueError:
            print("\n❌ Noto'g'ri summa!")
        
        input("\nDavom etish uchun Enter bosing...")
    
    def tarixni_korsatish(self):
        """Tranzaksiyalar tarixini ko'rsatish"""
        self.ekranni_tozalash()
        print(self.joriy_hisob.tarixni_korsatish(10))
        input("\nOrqaga qaytish uchun Enter bosing...")
    
    def chiqish(self):
        """Tizimdan chiqish"""
        self.ekranni_tozalash()
        print("\n" + "="*60)
        print("XAYR, TASHRIFINGIZ UCHUN RAHMAT!".center(60))
        print("="*60)
        self.joriy_hisob = None
    
    def ishga_tushirish(self):
        """Bankomatni ishga tushirish"""
        while True:
            if self.kirish():
                self.asosiy_menyu()
            
            davom = input("\nBoshqa foydalanuvchi kirmoqchimi? (h/y): ").strip().lower()
            if davom != 'h':
                self.ekranni_tozalash()
                print("\n" + "="*60)
                print("DASTUR TUGATILDI".center(60))
                print("="*60)
                break


if __name__ == "__main__":
    print("\n" + "="*60)
    print("DEMO HISOBLAR".center(60))
    print("="*60)
    print("\nHisob 1:")
    print("  Karta: 1234567890123456")
    print("  PIN: 1234")
    print("  Ism: Ali Valiyev")
    print("  Balans: 1,000,000 so'm")
    print("\nHisob 2:")
    print("  Karta: 9876543210987654")
    print("  PIN: 4321")
    print("  Ism: Madina Karimova")
    print("  Balans: 500,000 so'm")
    print("\n" + "="*60)
    input("\nBoshlash uchun Enter bosing...")
    
    bankomat = Bankomat()
    bankomat.ishga_tushirish()
