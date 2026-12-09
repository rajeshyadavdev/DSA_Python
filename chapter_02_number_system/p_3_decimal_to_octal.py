def decimal_to_octal(decimal: int) -> str:
  
    if decimal == 0:
        return "0"
      
    octal: str = ""
    while decimal > 0:
      ocatal = str(decimal % 8) + ocatal
      decimal //= 8
    return octal     

        
       
if __name__ == "__main__":
    decimal:int = 18
    result:str = decimal_to_octal(decimal)
    print(f"Decimal:{decimal} = Octal:{result}")  
  
# Decimal:18 = Octal:22