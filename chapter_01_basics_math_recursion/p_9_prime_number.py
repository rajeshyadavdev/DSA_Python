from math import isqrt


def check_prime_number(number: int) -> bool:
    if number < 2:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False

    limit = isqrt(number)
    for i in range(3, limit + 1, 2):
        if number % i == 0:
            return False

    return True


if __name__ == "__main__":
    result = check_prime_number(12)
    if result:
        print("Prime")
    else:
        print("Not Prime.")