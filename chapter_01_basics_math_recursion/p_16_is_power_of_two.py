def is_power_of_two(number: int) -> bool:
    if number <= 0:
        return False

    while number % 2 == 0:
        number //= 2

    return number == 1


if __name__ == "__main__":
    print(is_power_of_two(16))  # True