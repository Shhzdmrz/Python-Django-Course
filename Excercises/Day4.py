# print("My name is ", 'Ali')
# print("My name is ", 'Maham')
# print("My name is ", 'Adeel')
# print("My name is ", 'Bilal')

# def print_my_name(name):
#     print("My name is ", name)

# def add_two_numbers(num1, num2):
#     print("Number 1: ", num1)
#     print("Number 2: ", num2)
#     return num1 + num2

# print('Process Done.')

# num1 = int(input('Please enter first number: '))
# num2 = int(input('Please enter second number: '))

# result = add_two_numbers(num1, num2)
# print("Result is: ", result)
# print_my_name('Ali')
# print_my_name('Maham')    
# print_my_name('Adeel')
# print_my_name('Bilal')

# def add_number(a, b):
#     if(a <= 0 or b <= 0):
#         print("Please enter positive numbers only.")
#         return
    
#     print("Number 1: ", a)
#     print("Number 2: ", b)
#     return a + b

# num1 = int(input('Please enter first number: '))
# num2 = int(input('Please enter second number: '))

# result = add_number(num1, num2)
# print("Result is: ", result)
# # result = add_numbe, result)

# def calculate_area(height, width):
#     print(height * width)

# calculate_area(5, 5)

# def SumOfNumbers(nums):
#     sum = 0
#     for num in nums:
#         sum += num
#     return sum

# def print_sum_result(result, count):
#     print("Sum of numbers is: ", result)
#     print("Length of numbers is: ", count)

# arr1 = [1, 2, 3, 4, 5, 6]
# arr2 = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
# result1 = SumOfNumbers(arr1)
# print_sum_result(result1, len(arr1))
# # print("First sum of numbers is: ", result1)

# result2 = SumOfNumbers(arr2)
# print_sum_result(result2, len(arr2))
# # print("Second sum of numbers is: ", result2)

# def print_some_numbers(a: int, b: int) -> int:
#     if(a > 0 and b > 0):
#         print("Number 1: ", a)
#         print("Number 2: ", b)
        
#     print("print_some_numbers Process Done.")

# print_some_numbers()

usd_rate = 280 # fixed value, change with precaution

def to_pkr(usd_amount):
    # usd_rate = 282
    total = usd_rate * usd_amount
    print("Total in PKR: ", total)

to_pkr(100)
