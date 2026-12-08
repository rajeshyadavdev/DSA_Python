def trailing_zeros_in_factorial(number: int) -> int:
    if number < 0:
        raise ValueError("Number must be non-negative.")

    count: int = 0
    while number >= 5:
        number //= 5
        count += number

    return count


if __name__ == "__main__":
    print(trailing_zeros_in_factorial(15))  # 3