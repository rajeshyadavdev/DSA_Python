def decimal_to_hex(decimal: int) -> str:
    if decimal == 0:
        return "0"
    digits = "0123456789ABCDEF"
    hex_str = ""
    while decimal > 0:
        hex_str = digits[decimal % 16] + hex_str
        decimal //= 16
    return hex_str


if __name__ == "__main__":
  decimal: int = 300  
  result: str = decimal_to_hex(decimal)
  print(f"Decimal:{decimal} = Hex:{result}")

# Decimal:300 = Hex:12C  