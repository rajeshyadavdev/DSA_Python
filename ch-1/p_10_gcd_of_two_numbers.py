def gcd_of_numbers(first_number: int, second_number: int) -> int:
    if first_number <= 0 or second_number <= 0:
        raise ValueError("Numbers must be positive.")

    while second_number != 0:
        remainder = first_number % second_number
        first_number = second_number
        second_number = remainder

    return first_number


if __name__ == "__main__":
    result = gcd_of_numbers(24, 36)
    print(result)  # 12