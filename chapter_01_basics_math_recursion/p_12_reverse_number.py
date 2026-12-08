def reverse_integer(number: int) -> int:
    sign: int = -1 if number < 0 else 1
    num: int = abs(number)
    reversed_number: int = 0

    while num > 0:
        remainder: int = num % 10
        reversed_number = reversed_number * 10 + remainder
        num //= 10

    result: int = sign * reversed_number

    # 32-bit signed integer overflow check (LeetCode standard)
    if result < -(2**31) or result > (2**31) - 1:
        return 0

    return result


if __name__ == "__main__":
    print(reverse_integer(123))   # 321
    print(reverse_integer(-123))  # -321