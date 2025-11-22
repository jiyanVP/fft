class Products:
    bozor = []
    def __init__(self,tittle,price,year):
        self.tittle = tittle
        self.price = price
        self.year = year
        self.type = ''

    def info(self):
        print(f"tittle: {self.tittle},price: {self.price} year: {self.year}")

    def add_product(self):

        tittle = input("Tittle:")
        price = int(input("Price:"))
        year = int(input("Year:"))

        mahsulot = Products(tittle,price,year)
        Products.bozor.append(mahsulot)
        print("Mahsuolt qoshildi")

    def del_product(self):
        fuck = input("Ochirmoqchi bolgan mahsulotingizni turi:")

        for item in Products.bozor:
            if item.tittle == fuck:
                Products.bozor.remove(item)
                print("Mahsulot ochirldi")
                return

class Cars(Products):
    park = []
    def __init__(self,tittle,model,price,year,color):
        super().__init__(tittle,price,year)
        self.model = model
        self.color = color
        self.type = ''

    def info(self):
        return f'Tittle: {self.tittle} Model: {self.model} Price: {self.price} Year: {self.year} Color: {self.color}'

    def add_product(self):

        tittle = input("Tittle:")
        model = input("model:")
        price = int(input("Price:"))
        year = int(input("Year:"))
        color = input("Color:")

        car = Cars(tittle,model,price,year,color)
        Cars.park.append(car)
        print("Mashina muvaffaqiyatli qoshildi>>")

    def del_product(self):
        fuck = input("Ochirmoqchi bolga moshina modelini kriting:")

        for item in Cars.park:
            if item.model == fuck:
                Cars.park.remove(item)
                print("Moshina ochirildi")
                return

def manager():
    while True:
        print("\n========== MANAGER ==========")
        print("1. Mahsulot qo'shish")
        print("2. Mashina qo'shish")
        print("3. Mahsulot o'chirish")
        print("4. Mashina o'chirish")
        print("5. Barcha mahsulotlarni ko'rish")
        print("6. Barcha mashinalarni ko'rish")
        print("0. Chiqish")
        print("==============================")

        choice = input("Tanlov: ")

        if choice == "1":
            obj = Products("", 0, 0)
            obj.add_product()
        elif choice == "2":
            obj = Cars("", "", 0, 0, "")
            obj.add_product()
        elif choice == "3":
            obj = Products("", 0, 0)
            obj.del_product()
        elif choice == "4":
            obj = Cars("", "", 0, 0, "")
            obj.del_product()
        elif choice == "5":
            print("\n--- Mahsulotlar ---")
            for item in Products.bozor:
                item.info()
        elif choice == "6":
            print("\n--- Mashinalar ---")
            for car in Cars.park:
                print(car.info())
        elif choice == "0":
            print("<< Xayr salomat boling >>")
            break

        else:
            print("Tanlov xato>>")

manager()









