# def binary_to_decimal(binary: str) -> int:
#     decimal: int = 0
#     for digit in binary:
#         decimal = decimal * 2 + int(digit)
#     return decimal


# def binary_to_hex(binary: str) -> str:
#     if binary == "0":
#         return "0"
#     decimal: int = binary_to_decimal(binary)
#     digits: str = "0123456789ABCDEF"
#     hex_str: str = ""
#     while decimal > 0:
#         hex_str = digits[decimal % 16] + hex_str
#         decimal //= 16
#     return hex_str

# Best way
def binary_to_hex(binary: str) -> str:
    nibble_to_hex = {
        "0000": "0", "0001": "1", "0010": "2", "0011": "3",
        "0100": "4", "0101": "5", "0110": "6", "0111": "7",
        "1000": "8", "1001": "9", "1010": "A", "1011": "B",
        "1100": "C", "1101": "D", "1110": "E", "1111": "F",
    }
    parts: list[str] = []
    for i in range(len(binary), 0, -4):
        chunk = binary[max(0, i - 4):i].zfill(4)
        parts.append(nibble_to_hex[chunk])
    return "".join(reversed(parts))

if __name__ == "__main__":
    binary: str = "101010"
    result: str = binary_to_hex(binary)
    print(f"Binary:{binary} = Hex:{result}")
# Binary:101010 = Hex:2A