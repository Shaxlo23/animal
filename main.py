print('no1')
class Animal:
    type = "Mammal"
    def __init__(self,name, age):
        self.name=name
        self.age=age
hayvon1=Animal('Mushuk',3)
hayvon2=Animal('Kuchuk',4)

print(hayvon1.name, hayvon1.age)
print(hayvon2.name, hayvon2.age)

hayvon1.type='Kemiruvchi'

print("hayvon1 type:", hayvon1.type)
print("hayvon2 type:", hayvon2.type)
print("Animal type:", Animal.type)

print('no2')
class Laptop:
    def __init__(self,brand, model, ram, price):
        self.brand=brand
        self.model=model
        self.ram=ram
        self.price=price
    def __str__(self):
        return f"Bu laptop {self.brand}i, shu {self.model}da,shu {self.ram}da va uni narxi {self.price}"
komp=Laptop('Lenovo', "ThinkPad X1 Carbon", 16, 1400)
kom1=Laptop("Lenovo", "Legion 5 Pro", 32, 1800)
print(komp)
print(kom1)

print('no3')
class Student:
    school = "Najot Ta'lim"
    def __init__(self,name, age, course):
        self.name=name
        self.age=age
        self.course=course
    def student_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Course: {self.course}")
        print(f"School: {Student.school}")
student1=Student('Shahlo',12,'IT')
print(student1.name, student1.age, student1.course,Student.school)
student1.age=15
print(student1.name, student1.age, student1.course, Student.school)

print('no4')
class Phone:  