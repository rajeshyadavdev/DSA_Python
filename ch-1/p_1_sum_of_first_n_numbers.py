def sum_of_first_n_numbers(number: int) -> int:
    if number < 0:
        raise ValueError("number must be non-negative.")
    return (number * (number + 1)) // 2


if __name__ == "__main__":
    result: int = sum_of_first_n_numbers(number=6)
    print(result)