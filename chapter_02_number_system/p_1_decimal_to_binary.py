def decimal_to_binary(decimal: int)->str:
    binary: str = ""
    
    if decimal == 0:
        return "0"
    
    while decimal > 0:
        binary = str(decimal % 2) + binary
        decimal //= 2
    return binary


if __name__ == "__main__":
    decimal:int = 18
    result:str = decimal_to_binary(decimal)
    print(f"Decimal:{decimal} = Binary:{result}")  
  
# Decimal:18 = Binary:10010 