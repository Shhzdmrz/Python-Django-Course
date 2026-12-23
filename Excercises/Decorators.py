def announce(f):
    def wrapper(*x, **y):
        print('before')
        result = f(*x, **y)
        print('after')
        print(f'Func: {f.__name__}')
        return result
    return wrapper

@announce
def add_numbers(c, d):
    print(f'c: {c}')
    print(f'd: {d}')
    return c + d

print(add_numbers(10, 50))

# @announce
# def greet(a, b, c):
#     return a + b + c

# print(greet(2,3,4))

# some code to return page
# def shout(txt):
#     return txt.upper()

# yall = shout
# # yall('salam')

# def apply(func, value):
#     return func(value)

# # print(apply(yall, 'salam'))
# # print(apply(shout, 'salam'))
# print(apply(len, 'Hello'))
# len('hello')

# def count_up(count):
#     print(f'Count: {count}')
#     n = 1
#     while n <= count:
#         yield n
#         n+=1

# # for i in count_up(5):
# #     print(i, end='')
# gen_ex = count_up(2)
# print(next(gen_ex))
# print(next(gen_ex))

# for i in gen_ex:
#     print(i, end='')


# import time
# from functools import wraps

# def timer(func):
#     @wraps(func)
#     def wrapper(*a, **b):
#         start = time.perf_counter()
#         result = func(*a, **b)
#         t = time.perf_counter() - start
#         print(f'{func.__name__} {t:.4f}')
#         return result
#     return wrapper

# def log_call(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         parts = [repr(a) for a in args] + [f'{k}={b!r}' for k, b in kwargs.items()]
#         print(f'Calling {func.__name__} ({', '.join(parts)})')
#         return func(*args, **kwargs)
#     return wrapper

# @timer
# @log_call
# def slow_sum(n: int) -> int:
#     sum = 0
#     i = 1
#     while i <= n:
#         sum +=i
#         i +=1
#     return sum

# val = int(input('Enter value: '))
# print(slow_sum(val))




# from functools import wraps

# def announce(func):
#     # @wraps(func)
#     def wrapper(*a, **b):
#         print('Before')
#         func(*a, **b)
#         print(f"inside wrapper {func.__name__}")
#     print(f"outside wrapper {func.__name__}")
#     return wrapper

# @announce
# def greet(a, b):
#     """Adds two numbers."""
#     print(a + b)

# greet(2, 5)

# print(greet.__name__)  # Prints 'wrapper' instead of 'greet'!
# print(greet.__doc__)   # Prints None instead of 'Adds two numbers.'


# with open("app.log", "w") as f:
#         f.write("INFO start\nERROR disk full\nINFO retry\nERROR timeout\nINFO done\n")
#     print("ERROR lines:", sum(1 for line in read_lines("app.log") if "ERROR" in line))

# def count_up(limit):
#     n = 1
#     while n <= limit:
#         yield n
#         n += 1
 
# for x in count_up(3):
#     print(x)          # 1 2 3
 
# gen = count_up(2)
# print(next(gen))      # 1
# print(next(gen))      # 2
# print(next(gen, "done"))  # done

# import time
# from functools import wraps

# def timer(func):
#     @wraps(func)
#     def wrapper(*a, **b):
#         start = time.perf_counter()
#         result = func(*a, **b)
#         end = time.perf_counter() -start
#         print(f"{func.__name__} {end:.4f}s")
#         return result
#     return wrapper

# def log_call(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         parts = [repr(a) for a in args] + [f"{k}={v!r}" for k, v in kwargs.items()]
#         print(f"Calling {func.__name__}({', '.join(parts)})")
#         return func(*args, **kwargs)
#     return wrapper

# @timer
# @log_call
# def slow_sum(n):
#     total = 0
#     for i in range(1, n + 1):
#         total += i
#     return total

# print(slow_sum(1000000))

# from functools import wraps

# def timer(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         return func(*args, **kwargs)
#     return wrapper

# @timer
# def greet():
#     """Says salam to the user."""
#     print("Salam!")

# print(greet.__name__)  # Output: wrapper   <-- WRONG! It lost its name!
# print(greet.__doc__) 

# def announce(f):
#     def wrapper(*a, **b):
#         print('Start')
#         result = f(*a, **b)
#         print('End')
#         return result
#     return wrapper

# @announce
# def greet(a, b):
#     print('salam')
#     return a + b

# print('print before greet')
# print(greet(5, 10))

# class Student:
#     def __init__(self, name):
#         self.name = name
#         self._mark = 0

#     @property
#     def mark(self):
#         return self._mark

#     def set_mark(self, result):
#         if result < 0:
#             raise ValueError('Marks cannot be negative.')
#         self._mark = result

#     # @mark.setter
#     # def mark(self, result):
#     #     if result < 0:
#     #         raise ValueError('Marks cannot be negative.')
#     #     self._mark = result

#     def is_pass_subject(self):
#         return self._mark > 0

#     def __str__(self):
#         return f"Student: {self.name}, Marks: {self._mark}"

# s = Student('Ali')
# s.set_mark(10)
# print(s)



#def shout(text):
#     return text.upper()

# yell = shout
# print(yell('SALAM'))

# def apply(func, value):
#     return func(value)

# print(apply(len, "hello"))
# print(apply(yell, 'hi'))

# @timer: print how long a function took
# @log_call: print the name and arguments
# Apply both to slow_sum(n), a loop adding 1..n
# The result must still be returned
# Bonus: stack both on one function

# @timer
# @log_call
# def slow_sum(n): ...
# print(slow_sum(1_000_000))

# Output:
# Calling slow_sum(1000000)
# slow_sum 0.0412s
# 500000500000


# import time
# from functools import wraps

# def timer(func):
#     @wraps(func)

#     def wrapper(*args, **kwargs):
#         start = time.perf_counter()
#         result = func(*args, **kwargs)
#         t = time.perf_counter() - start
#         print(f'{func.__name__} {t:.4f}s')
#         return result
#     return wrapper

# @timer
# def add_two_number(a, b):
#     time.sleep(1)
#     return a + b

# total = add_two_number(4, 5)
# print('Total: ', total)
# print('Function name: ', add_two_number.__name__)



# print("decorator functions")

# def announce(func):
#     def wrapper():
#         print('Before')
#         func()
#         print('After')
#     return wrapper

# @announce
# def greet():
#     print('salam')

# greet()