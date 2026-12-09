def hex_to_decimal(hex_str: str) -> int:
    decimal:int = 0
    for digit in hex_str:
        decimal = decimal * 16 + int(digit, 16)
    return decimal


if __name__ == "__main__":
  hex: str = "B2"  
  result:int = hex_to_decimal(hex)
  print(f"Hex:{hex} = Decimal:{result}")  
  
# Hex:B2 = Decimal:178  