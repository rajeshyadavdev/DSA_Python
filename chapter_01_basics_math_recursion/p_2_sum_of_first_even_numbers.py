def sum_of_first_even_numbers(number: int) -> int:
    if number < 0:
        raise ValueError("Number must be non-negative.")
    return number * (number + 1)


def sum_of_first_odd_numbers(number: int) -> int:
    if number < 0:
        raise ValueError("Number must be non-negative.")
    return number * number


if __name__ == "__main__":
    print(sum_of_first_even_numbers(number=4))  # 20
    print(sum_of_first_odd_numbers(number=4))   # 16