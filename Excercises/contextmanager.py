import time
import os
from contextlib import contextmanager

@contextmanager
def stopwatch(label):
    start = time.perf_counter()
    try:
        yield
    finally:
        took = time.perf_counter() - start
        print(f'{label} took {took:.4f}s')

class TempFile:
    def __init__(self, path):
        self._path = path

    def __enter__(self):
        with open(self._path, 'w') as f:
            f.write("")
        return self._path

    def __exit__(self, exc_type, exc, tb):
        if os.path.exists(self._path):
            os.remove(self._path)

        if exc_type is ZeroDivisionError:
            print("Suppressed ZeroDivisionError!")
            return True
        return False

with stopwatch('TempFile task'):
    with TempFile('scratch.txt') as path:
        time.sleep(1)
        print(os.path.exists(path))
        x = 10 / 0

print(os.path.exists("scratch.txt"))  # False
        
# import time
# from contextlib import contextmanager

# @contextmanager
# def stopwatch(label):
#     start = time.perf_counter()
#     try:
#         yield
#     finally:
#         took = time.perf_counter() - start
#         print(f"{label}: {took:.3f}s")

# with stopwatch('download'):
#     time.sleep(1)



# class Managefile:
#     def __enter__(self):
#         pass
#     def __exit__(self, exc_type, exc, tb):
#         pass
        