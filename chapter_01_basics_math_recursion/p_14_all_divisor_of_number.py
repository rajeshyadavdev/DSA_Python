from math import isqrt


def all_divisor_of_number(number: int) -> list[int]:
    if number < 0:
        raise ValueError("Number must be non-negative.")
    if number == 0:
        return []

    divisors: list[int] = []
    limit = isqrt(number)

    for i in range(1, limit + 1):
        if number % i == 0:
            divisors.append(i)
            paired_divisor = number // i
            if paired_divisor != i:
                divisors.append(paired_divisor)

    divisors.sort()
    return divisors


if __name__ == "__main__":
    result = all_divisor_of_number(36)
    print(result)  # [1, 2, 3, 4, 6, 9, 12, 18, 36]