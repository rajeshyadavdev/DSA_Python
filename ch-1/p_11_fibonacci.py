def fabonacci_numbers(number: int) -> list:
  if number < 0:
    raise ValueError("Number must be non-negative.")
  if number == 0:
    return []
  if number == 1:
    return [0]
  
  first,second = 0,1
  series = [first,second]
  for _ in range(2,number):
    next_val = first + second
    series.append(next_val)
    first,second = second,next_val
  return series  
    
    
  
if __name__ == "__main__":
    result = fabonacci_numbers(7)
    print(result)  # [0, 1, 1, 2, 3, 5, 8]