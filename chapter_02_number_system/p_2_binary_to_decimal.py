def binary_to_decimal(binary: str) -> int:
  
    decimal: int = 0  
    for digit in binary:
        decimal = decimal * 2 + int(digit)
    return decimal    

        
       
if __name__ == "__main__":
    binary:str = "10101"
    result:int = binary_to_decimal(binary)
    print(f"Binary:{binary} = Decimal:{result}")  
  
# Binary:10101 = Decimal:21        