#class
#insance
#constructor __int__
#__str__
#inheritance
#suprer function
#polymorphism

class Student:
    def marks(self):
        return 0

class Physics(Student):
    def __init__(self, m):
        self._m = m
    def marks(self):
        return self._m * 10

class Chemistry(Student):
    def __init__(self, m):
        self._m = m
    def marks(self):
        return self._m * 5

# p = Physics(5)
# print(p.marks())

p = Chemistry(5)
print(p.marks())



# class Vehicle:
#     def __init__(self, brand, wheel = None):
#         self._brand = brand
#         self._wheel = wheel

#     def set_number_wheel(self, wheel):
#         self._wheel = int(wheel)

#     def __str__(self):
#         return f"Brand: {self._brand}, Wheel: {self._wheel}"

# class Rikshaw(Vehicle):
#     def __init__(self, brand, wheel):
#         super().__init__(brand, wheel)


# v = Vehicle('Suzuki')
# v.set_number_wheel(4)
# print(v)

# r = Rikshaw('Sazgar', 3)
# print(r)


# class Student:
#     def __init__(self, name):
#         self.name = name
#         self._rollno = None

#     def set_rollno(self, rollno):
#         invalid_value = False
#         try:
#             self._rollno = int(rollno)
#         except ValueError as v:
#             invalid_value = True
#             print('Invalid value', v)

#         if(invalid_value == False):
#             self._rollno =  rollno


#     def __str__(self):
#         return f"Name: {self.name}, RollNo: {self._rollno}" 
#         # return repr(self)

# student1 = Student('ali')#ali
# # student1._rollno = 'abc'
# student1.set_rollno('abc')
# # student2 = Student('sara')#sara
# print(student1)

#attribute
# name
# marks
# rollno