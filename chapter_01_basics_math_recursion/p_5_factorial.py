def factorial(number:int) -> int:
    if number < 0:
        raise ValueError("Number must be non-negative.")
    if number <= 1:
        return 1
  
    return number * factorial(number-1)
  
if __name__ == "__main__":
    result = factorial(4)  
    print(result) # 24
    
    