def palindrome_number(number: int) -> bool:
    temp = number
    reverse_number = 0
    if number < 0:
        raise ValueError("Number must be non-negative.")
    
    while number >0:
      remainder = number % 10
      reverse_number = reverse_number * 10 + remainder
      number //= 10
    return temp == reverse_number 
    
    
if __name__ == "__main__":
  result = palindrome_number(1221)  
  if result:
    print("Palindrome")
  else:
    print("Not Palindrome")    