# -*- coding: utf-8 -*-
import random
from typing import List, Any

def generate_random_string(length: int = 10) -> str:
    letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    return ''.join(random.choice(letters) for _ in range(length))

def get_random_number(start: int = 0, end: int = 100) -> int:
    return random.randint(start, end)

def generate_random_list(length: int = 5, item_type: Any = int) -> List[Any]:
    if issubclass(item_type, str):
        item_type = str(item_type)
    return [item_type(random.randint(0, length)) for _ in range(length)]

def calculate_factorial(n: int) -> int:
    if n == 0:
        return 1
    else:
        return n * calculate_factorial(n - 1)

def generate_prime_numbers(limit: int = 50) -> List[int]:
    primes = []
    for num in range(2, limit + 1):
        is_prime = True
        for i in range(2, num):
            if (num % i) == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(num)
    return primes

def generate_random_date(start_year: int = 2000, end_year: int = 2023) -> str:
    from datetime import date
    start_date = date(start_year, 1, 1)
    end_date = date(end_year, 12, 31)
    delta = end_date - start_date
    random_day = start_date + timedelta(days=random.randint(0, delta.days))
    return random_day.strftime('%Y-%m-%d')

def get_random_words(num_words: int = 5) -> List[str]:
    with open('random_words.txt', 'r') as file:
        words = file.read().split()
    return [random.choice(words) for _ in range(num_words)]

# Print some random data
print("Random String:", generate_random_string())
print("Random Number:", get_random_number())
print("Random List of Integers:", generate_random_list())
print("Factorial of 5:", calculate_factorial(5))
print("Prime Numbers up to 30:", generate_prime_numbers(30))
print("Random Date between 2000 and 2023:", generate_random_date())