def sum_of_digits(number: int) -> int:
    if number < 0:
        raise ValueError("Number must be non-negative.")

    digit_sum: int = 0
    while number > 0:
        rem = number % 10
        digit_sum += rem
        number //= 10

    return digit_sum


if __name__ == "__main__":
    result = sum_of_digits(123)
    print(result)  # 6
    
    