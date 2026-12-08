def power_of_number(base: float, exp: int) -> float:
    if exp == 0:
        return 1.0
    if exp < 0:
        return 1.0 / power_of_number(base, -exp)

    return base * power_of_number(base, exp - 1)


if __name__ == "__main__":
    print(power_of_number(2, 2))  # 1024.0