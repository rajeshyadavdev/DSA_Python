def binary_to_decimal(binary: str) -> int:
  
    if binary == "0":
        return 0
    decimal: int = 0  
    for digit in binary:
        decimal = decimal * 2 + int(digit)
    return decimal    

        
       
if __name__ == "__main__":
    binary:str = "1011"
    result:str = binary_to_decimal(binary)
    print(f"Decimal of binary {binary} is {result}")  
  
# Decimal of binary 1011 is 11        