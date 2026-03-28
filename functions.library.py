def is_even(number: int) -> bool:
    """Return True if number is even."""
    return number % 2 == 0


def is_odd(number: int) -> bool:
    """Return True if number is odd."""
    return number % 2 != 0


def get_even_numbers(limit: int) -> list:
    """List of even numbers from 1 to limit inclusive."""
    if limit < 1:
        return []
    return [n for n in range(1, limit + 1) if is_even(n)]


def get_odd_numbers(limit: int) -> list:
    """List of odd numbers from 1 to limit inclusive."""
    if limit < 1:
        return []
    return [n for n in range(1, limit + 1) if is_odd(n)]


def count_even_odd(limit: int) -> tuple:
    """Count of evens and odds from 1..limit inclusive."""
    evens = get_even_numbers(limit)
    odds = get_odd_numbers(limit)
    return len(evens), len(odds)


def generate_number_summary(limit: int) -> dict:
    """Summary dict for numbers up to limit."""
    evens = get_even_numbers(limit)
    odds = get_odd_numbers(limit)
    return {
        'even_numbers': evens,
        'odd_numbers': odds,
        'even_count': len(evens),
        'odd_count': len(odds),
    }


def arithmetic_pattern(n: int, first_term: int, common_difference: int) -> int:
    """nth term of arithmetic progression."""
    return first_term + (n - 1) * common_difference


def geometric_pattern(n: int, first_term: int, common_ratio: int) -> int:
    """nth term of geometric progression."""
    return first_term * (common_ratio ** (n - 1))


class PatternGenerator:
    def make_square(self, size: int, symbol: str) -> str:
        if size <= 0:
            return "Please enter a number bigger than 0"
        rows = [" ".join(symbol for _ in range(size)) for _ in range(size)]
        return "\n".join(rows)

    def make_cube(self, size: int, symbol: str) -> str:
        if size <= 0:
            return "Please enter a number bigger than 0"
        layers = []
        for layer in range(1, size + 1):
            rows = [" ".join(symbol for _ in range(size)) for _ in range(size)]
            layers.append(f"Layer {layer}")
            layers.extend(rows)
        return "\n\n".join(layers)


def is_prime(n: int) -> bool:
    """Return True if n is prime."""
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def prime_factors(n: int) -> list:
    """Return prime factors of n."""
    if n <= 1:
        return []
    factors = []
    while n % 2 == 0:
        factors.append(2)
        n //= 2
    i = 3
    while i * i <= n:
        while n % i == 0:
            factors.append(i)
            n //= i
        i += 2
    if n > 1:
        factors.append(n)
    return factors


def divisors(n: int) -> list:
    """Return all positive divisors of n."""
    if n <= 0:
        return []
    return [i for i in range(1, n + 1) if n % i == 0]


def is_divisible(n: int, k: int) -> bool:
    """Return True if n is divisible by k."""
    if k == 0:
        raise ValueError("k must be non-zero")
    return n % k == 0


def generate_primes(limit: int) -> list:
    """Generate prime numbers up to limit."""
    if limit < 2:
        return []
    return [i for i in range(2, limit + 1) if is_prime(i)]


def cubic_numbers(n: int) -> list:
    """Generate the first n cubic numbers (1^3, 2^3, 3^3, ...)"""
    return [i**3 for i in range(1, n + 1)]


def square_numbers(n: int) -> list:
    """Generate the first n square numbers (1^2, 2^2, 3^2, ...)"""
    return [i**2 for i in range(1, n + 1)]


def arithmetic_sequence(first_term: int, common_diff: int, n: int) -> list:
    """Generate arithmetic progression with first term and common difference"""
    return [first_term + i * common_diff for i in range(n)]


def geometric_sequence(first_term: int, common_ratio: int, n: int) -> list:
    """Generate geometric progression with first term and common ratio"""
    return [first_term * (common_ratio ** i) for i in range(n)]


def divisibility_sequence(divisor: int, n: int) -> list:
    """Generate numbers divisible by a given divisor"""
    return [divisor * i for i in range(1, n + 1)]


def display_pattern(pattern_name: str, pattern_list: list) -> None:
    """Display a pattern in a formatted way"""
    print(f"\n{pattern_name}:")
    print(", ".join(map(str, pattern_list)))
    print()