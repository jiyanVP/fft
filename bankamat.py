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
        tel = r"^[\+]?[(]?[0-9]{3}[)]?[-\s\.]?[0-9]{3}[-\s\.]?[0-9]{4,6}$"

        owner = input("Karta egasi:")
        seria = input("Karta seria raqammi:")
        balans = input("Karta balans:")
        password = input("Karta paroli:")
        if len(str(seria)) == 16 and len(password) == 4:
            return
        else:
            print("Malumot kritishda xatolik bor>>")
        phone = input("Telefon raqam:")
        if not re.match(tel,phone):
            print("Raqam notogri")
            return

        kartt = Card(owner,seria,balans,password)
        self.cards.append(kartt)

    def view_cards(self):
        for item in self.cards:
            print(f'owner: {item.owner} seria: {item.seria} balans: {item.balans} password: {item.password}')

    def del_card(self):
        fuck = input("Ochirmoqchi bolgan karta seriyasini kriting:")

        for item in self.cards:
            if item.seria == fuck:
                self.cards.remove(item.seria)

        else:
            print("bunday karta mavjud emas>>")

def card_manager(kart:ATM):
    while True:
        kod = input(f"1.add card \n 2.view cards \n 3.Delete card \n 4.break")

        if kod ==  '1':
            kart.add_card()
        elif kod == '2':
            kart.view_cards()
        elif kod == '3':
            kart.del_card()
        elif kod == '4':
            break

my_atm = ATM("mybank")

card_manager(my_atm)