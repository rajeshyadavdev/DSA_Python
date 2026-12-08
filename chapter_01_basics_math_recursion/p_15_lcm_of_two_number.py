def gcd_of_two_number(first_number: int, second_number: int) -> int:
    if first_number <= 0 or second_number <= 0:
        raise ValueError("Numbers must be positive.")

    while second_number != 0:
        remainder = first_number % second_number
        first_number = second_number
        second_number = remainder

    return first_number


def lcm_of_two_number(first_number: int, second_number: int) -> int:
    gcd: int = gcd_of_two_number(first_number, second_number)
    return (first_number // gcd) * second_number


if __name__ == "__main__":
    result = lcm_of_two_number(12, 18)
    print(result)  # 36