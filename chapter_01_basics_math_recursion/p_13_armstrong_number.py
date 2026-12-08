def count_digits(number: int) -> int:
    if number < 0:
        raise ValueError("Number must be non-negative.")
    if number == 0:
        return 1

    counter = 0
    while number > 0:
        counter += 1
        number //= 10
    return counter


def armstrong_number(number: int) -> bool:
    if number < 0:
        raise ValueError("Number must be non-negative.")

    temp = number
    total_digits: int = count_digits(number)
    sum_of_digit: int = 0

    for _ in range(total_digits):
        remainder: int = number % 10
        sum_of_digit += remainder**total_digits
        number //= 10

    return temp == sum_of_digit


if __name__ == "__main__":
    result = armstrong_number(153)
    if result:
        print("Armstrong number.")
    else:
        print("Not Armstrong number.")