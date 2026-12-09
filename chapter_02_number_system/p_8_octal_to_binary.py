def octal_to_binary(octal: str) -> str:
    octal_map = {
        "0": "000", "1": "001", "2": "010", "3": "011",
        "4": "100", "5": "101", "6": "110", "7": "111",
    }
    return "".join(octal_map[digit] for digit in octal)

if __name__ == "__main__":
    octal:str = "37"
    result:str = octal_to_binary(octal)
    print(f"Octal:{octal} = Binary:{result}")   

# Octal:37 = Binary:011111    