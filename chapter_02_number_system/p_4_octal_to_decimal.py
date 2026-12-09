def octal_to_decimal(octal: str) -> int:
  
    if octal == "0":
        return 0
    decimal: int = 0  
    for digit in octal:
        decimal = decimal * 4 + int(digit)
    return decimal    

        
       
if __name__ == "__main__":
    octal:str = "23"
    result:str = octal_to_decimal(octal)
    print(f"Octal {octal} = decimal {result}")  
  
# Octal 23 = decimal 11        