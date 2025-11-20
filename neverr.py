from http.cookiejar import offset_from_tz_string
from zipapp import create_archive


class Person:
    def __int__(self,name,phone,age):
        self.name = name
        self.phone = phone
        self.age = age

    def info(self):
        print(f"name: {self.name},phone: {self.phone}")


class Student(Person):
    def __init__(self,name,phone,age,student_id,group_id):
        super().__init__(name,phone,age)
        self.student_id = student_id
        self.group_id = group_id


s1 = Student()

# add card
# pul yechish
# pul qoshish
# sms hizmati on/off
# passwordni update qilish
