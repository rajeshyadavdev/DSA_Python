def count_digits(number:int) -> int:
    counter = 0
    if number < 0:
      raise ValueError("Number must be non-negative.")
    
    while number > 0:
      counter += 1
      number //= 10
    return counter
  
  
if __name__ == "__main__":
  result = count_digits(234)
  print(result)    # 3
      