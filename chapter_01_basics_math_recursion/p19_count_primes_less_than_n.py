from math import isqrt


def count_primes_less_than_n(limit: int) -> int:
    if limit <= 2:
        return 0

    is_prime: list[bool] = [True] * limit
    is_prime[0] = False
    is_prime[1] = False

    upper_bound: int = isqrt(limit - 1)
    for num in range(2, upper_bound + 1):
        if is_prime[num]:
            for multiple in range(num * num, limit, num):
                is_prime[multiple] = False

    return sum(is_prime)


if __name__ == "__main__":
    print(count_primes_less_than_n(20))  # 8