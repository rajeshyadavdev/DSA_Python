def octal_to_decimal(octal: str) -> int:
  
    decimal: int = 0  
    for digit in octal:
        decimal = decimal * 8 + int(digit)
    return decimal    

        
       
if __name__ == "__main__":
    octal:str = "237"
    result:int = octal_to_decimal(octal)
    print(f"Octal {octal} = decimal {result}")  
  
# Octal 237 = decimal 159        