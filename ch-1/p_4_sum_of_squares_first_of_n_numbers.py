def sum_of_squares_of_first_n_numbers(number: int) -> int:
    if number < 0:
        raise ValueError("Number must be non-negative.")
    return (number*(number+1)*(2*number+1))//6


if __name__ == "__main__":
    print(sum_of_squares_of_first_n_numbers(number=3))   