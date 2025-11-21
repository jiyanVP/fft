import re

class Card:
    def __init__(self,owner,seria,balans,password):
        self.owner = owner
        self.seria = seria
        self.phone = ''
        self.balans = balans
        self.password = password

    def get_info(self):
        return f'owner: {self.owner} seria: {self.seria} balans: {self.balans} password: {self.password}'

class ATM:
    def __init__(self,bank):
        self.bank = bank
        self.cards = []

    def add_card(self):

        owner = input("Karta egasi:")
        seria = int(input("Karta seria raqammi:"))
        password = int(input("Karta paroli:"))
        balans = int(input("Karta balans:"))
        if len(str(seria)) == 16 and len(str(password)) == 4:
            kartt = Card(owner, seria, balans, password)
            self.cards.append(kartt)
            return
        else:
            print("Karta seriyasi yoki passwordni kritishda xatolik bor>>")

    def view_cards(self):
        for item in self.cards:
            print(f'owner: {item.owner} seria: {item.seria} balans: {item.balans} password: {item.password}')

    def del_card(self):
        fuck = int(input("Ochirmoqchi bolgan karta seriyasini kriting:"))

        for item in self.cards:
            if item.seria == fuck:
                self.cards.remove(item)
                print("Karta ochirildi>>")
                break

        print("bunday karta mavjud emas>>")

    def off_money(self):
        fucker = int(input("Pul yechmoqchi bolgan kartangizni seriya raqamini kriting>>"))

        for item in self.cards:
            if item.seria == fucker:
                balance = int(input("Yechmoqchi bolgan summani kriting>>"))

                if item.balans >= balance:
                    item.balans -= balance
                    print("Pul muvaffaqiyatli yechildi!")
                    return
                else:
                    print("Kartada yetarli mablag' yo'q!")
                    return

            print("Bunday seriya raqamli karta topilmadi!")

    def add_money(self):
        pul = int(input("Pul qoshmoqchi bolgan karta seriyasini kriting>>"))

        for item in self.cards:
            if item.seria == pul:
                balanss = int(input("Qoshmoqchi bolgan summa ni kriting>>"))

                item.balans += balanss
                print("pul qoshildi")


def card_manager(kart:ATM):
    while True:
        kod = input(f"1.add card \n 2.view cards \n 3.Delete card \n 4.Pul yechish \n 5.Pul qoshish \n 6.break")

        if kod ==  '1':
            kart.add_card()
        elif kod == '2':
            kart.view_cards()
        elif kod == '3':
            kart.del_card()
        elif kod == '4':
            kart.off_money()
        elif kod == '5':
            kart.add_money()
        elif kod == '6':
            break

my_atm = ATM("mybank")

card_manager(my_atm)