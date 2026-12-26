def even_numbres():
    n = 0
    while True:
        yield n
        n += 2

gen = even_numbres()
print([next(gen) for _ in range(100)])

# for i in range(5):
#     print(next(gen))

# import os

# def read_lines(path):
#     if not os.path.exists(path):
#         with open(path, 'w') as f:
#             f.write('INFO: First log\nINFO: Second log\nERROR: First error\nWARNING: First warning\nERROR: Second error\n')

#     with open(path) as f:
#         for line in f:
#             yield line.strip()

# for line in read_lines('app.log'):
#     print(line)
# gen = read_lines('app.log')
# print(next(gen))

# errors = sum(1 for line in read_lines("app.log") if "ERROR" in line)
# print(errors)

# import sys
# big_list = [n * n for n in range(1000000)]
# big_gen  = (n * n for n in range(100))
 
# print(sys.getsizeof(big_list))   # about 8 MB
# print(sys.getsizeof(big_gen))    # about 200 bytes
 
# print(sum(big_gen))   # still works
# print(sum(big_gen))   # still works

# INFO: something
# ERROR: something
# WARNING: something

# def count_up(limit):
#     n = 1
#     while n <= limit:
#         yield n
#         n+=1

# for x in count_up(5):#0
#     print(x)

# gen = count_up(3)
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))




















# import os

# def even_numbers():
#     n = 0
#     while True:
#         yield n
#         n += 2

# gen = even_numbers()
# print([next(gen) for _ in range(5)])

# with open("app.log", "w") as f:
#         f.write("INFO start\nERROR disk full\nINFO retry\nERROR timeout\nINFO done\n")

# print(os.path.exists('app.log'))

# def read_lines(path):
#     with open(path) as f :
#         for line in f:
#             yield line.strip()

# print(sum(1 for line in read_lines('app.log') if "ERROR" in line))
# print(next(gen))

# def fibonacci(limit):
#     a = 0
#     b = 1
#     while a <= limit:
#         yield a
#         a, b = b, a + b

# print(list(fibonacci(50)))

# def count_up(limit):
#     n = 1
#     while n <= limit:
#         yield n
#         n += 1

# for x in count_up(5):
#     print(x)