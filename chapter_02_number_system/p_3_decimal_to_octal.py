def decimal_to_octal(decimal: int) -> str:
  
    if decimal == 0:
        return 0
      
    ocatal: str = ""
    while decimal > 0:
      ocatal = str(decimal % 4) +ocatal
      decimal //= 4
    return ocatal     

        
       
if __name__ == "__main__":
    decimal:int = 11
    result:str = decimal_to_octal(decimal)
    print(f"Decimal of ocatal {decimal} is {result}")  
  
# Decimal of ocatal 11 is 23