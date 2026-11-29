
# Fibonacci Iterator

class Fibonacci:

    def __init__(self, limit):
        self.limit = limit
        self.a = 0
        self.b = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.a >= self.limit:
            raise StopIteration

        value = self.a
        self.a, self.b = self.b, self.a + self.b

        return value

# Example usage
for num in Fibonacci(10):
    print(num)

#second Q
import time

from functools import wraps

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):

        start_time = time.time()

        result = func(*args, **kwargs)

        end_time = time.time()

        elapsed_time = end_time - start_time

        print(f"Execution time: {elapsed_time:.6f} seconds")

        return result

    return wrapper
@timer
def compute_sum():
    return sum(range(1000000))


result = compute_sum()

print("Result:",result)
print("Function Name:", compute_sum.__name__)
