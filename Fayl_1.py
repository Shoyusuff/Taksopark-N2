
class User:
    def __init__(self, name, phone, seria, age):
        self.username = name
        self.phone = phone
        self.seria = seria
        self.age = age
        self.password = "0000"
        self.is_active = True
        self.is_admin = False

    def edit(self):
        field = input(' 1:username\n 2:phone \n 3:age: \n 4:password :')
        new_field = input('new : ')
        if field == '1':
            self.username = new_field
        elif field == '2':
            self.phone = new_field
        elif field == '3':
            self.age = new_field
        elif field == '4':
            self.password = new_field

u1 = User('user',12345,12345,54)

class Car:
    def __init__(self, model, brand, year, seria, ):
        self.model = model
        self.brand = brand
        self.year = year
        self.seria = seria
        self.is_active = True


class Order:
    def __init__(self, user:User, car:Car, date_start, date_end):
        self.user=user
        self.car=car
        self.date_start = date_start
        self.date_end = date_end
        self.is_active = True


class Park:
    def __init__(self, title):
        self.title = title
        self.users = []
        self.cars = []
        self.orders = []

    def public_cars(self):
        count = 0
        for item in self.cars:
            if item.is_active:
                count += 1
                print(f'{count}. model: {item.model} brand:{item.brand}')
    def add_user(self):
        name =input('username:')
        phone =input('phone:')
        seria =input('seria:')
        age =input('age:')
        password=input('password:')
        u = User(name,phone,seria,age)
        u.password=password
        self.users.append(u)
    def view_users(self):
        count = 0
        for item in self.users:
            count+=1
            print(f"{count}. username: {item.username} phone:{item.phone} seria:{item.seria}")
    def add_car(self):
        model = input('model:')
        brand = input('brand:')
        seria = input('seria:')
        year = input('year:')
        u = Car(model, brand, year, seria)
        self.cars.append(u)

    def view_cars(self):
        count = 0
        for item in self.cars:
            count += 1
            print(f"{count}. model: {item.model} brand:{item.brand} year:{item.year} seria:{item.seria}")

    def login(self):
        for i in range(3):
            name = input("username: ")
            password = input("password: ")
            for item in self.users:
                if item.username == name and item.password == password:
                    return item, True
            print("nmadir xato ketdi qayta urining!")
        print("urinishlar soni tugadi! \nSALOMAT BO'LING")
        return 0, False

    def add_order(self, u: User):
        self.view_cars()
        try:
            car_index = int(input("mashinani tanlang: ")) - 1
            if 0 <= car_index < len(self.cars):
                car = self.cars[car_index]
                start = input("boshlanish sanasi: ")
                end = input("tugash sanasi: ")
                order = Order(u, car, start, end)
                self.orders.append(order)
                print(f"buyurtma qo‘shildi: {u.username}  {car.model}")
            else:
                print("noto‘g‘ri tanlov")
        except ValueError:
            print("tartib raqamini tanlang")

    def view_orders(self):
        if not self.orders:
            print("buyurtmalar yo‘q")
        else:
            count=0
            for x in self.orders:
                count+=1
                print(f"{count}. user: {x.user.username}, car: {x.car.model}, {x.date_start} >> {x.date_end}")


park = Park('park1')
admin = User('admin', 123456, 1234, 12)
admin.is_admin = True
park.users.append(admin)
park.users.append(u1)
#
def taxi_manager(p:Park,u:User):
    while True:
        kod = input(" 1.edit \n 2. public cars \n 3.buyurtma berish\n 4. ortga qaytish \n 5. break :")
        if kod=='1':
            u.edit()
        elif kod=='2':
            p.public_cars()
        elif kod=="3":
            p.add_order(u)
        elif kod=="4":
            park_manager(p)
            break
        else:
            break


def admin_manager(p:Park,u:User):
    while True:
        kod = input(" 1. add user\n 2. add car \n 3. view users \n 4. views cars \n 5. orderlarni ko'rish\n 6. ortga qaytish\n 7. break : ")
        if kod=='1':
            p.add_user()
        elif kod=='2':
            p.add_car()
        elif kod=='3':
            p.view_users()
        elif kod=='4':
            p.view_cars()
        elif kod=="5":
            p.view_orders()
        elif kod=="6":
            park_manager(p)
            break
        else:
            break
# admin_manager(park,u1)

def park_manager(p: Park):
    item = p.login()
    if item[1]:
        print(f"\n Assalomu alekum {item[0].username}")
        if item[0].is_admin:
            admin_manager(p,item[0])
        else:
            taxi_manager(p,item[0])
    else:
        print("xato")


park_manager(park)
