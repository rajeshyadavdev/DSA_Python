# Chapter 2: Number System — Complete Notes & 20 Drill Questions

> **Complete Theory (Part 1 to 6) + Python Helpers + 20 Non-Duplicate Practice Drills**

---

## Topic Concept (Simple Way)

- **Positional Base System:** Har number system ka ek base (`b`) hota hai (`2` binary, `8` octal, `10` decimal, `16` hexadecimal). Right se left (`0` index se) har digit ki value `digit * (b^i)` hoti hai.
- **Base Conversions:** Ek base se doosre mein jaane ke liye repeated division/multiplication ya binary grouping (`3` bits = `1` octal, `4` bits = `1` hex) kaam aata hai.
- **Signed Representation & Bit Arithmetic:** Negative numbers ke liye 2's complement use hota hai, aur binary addition, subtraction, multiplication, aur division bits aur carry/borrow ke rules par chalti hai.

---

## Best Approach Rule for Chapter 2

- **Grouping First for 2 / 8 / 16:** Binary, octal, aur hexadecimal ke beech `3-bit` aur `4-bit` grouping shortcut sabse fast aur error-free hota hai (`O(k)`).
- **2's Complement for Subtraction:** Subtraction ko 2's complement addition mein badalne se hardware aur bit-level logic kaafi clean ho jaata hai.

---

## Part 1: Binary Number System (Base 2)

- **Base:** `2` | **Allowed Digits:** `0`, `1`

### A. Decimal -> Binary

- **Trick:** Number ko `2` se divide karte jao aur remainders ko **neeche se upar** padho.
- **Shortcut (Power-of-2 Greedy):** `1, 2, 4, 8, 16, 32, 64...` mein se number se chhoti ya barabar sabse badi power ghatao (`1` likho), baaki jagah `0`.
- **Solved 1 (`13`):** `13/2=6 (R=1)` -> `6/2=3 (R=0)` -> `3/2=1 (R=1)` -> `1/2=0 (R=1)` => **`1101`**
- **Solved 2 (`25`):** `16 + 8 + 1` => **`11001`**

### B. Binary -> Decimal

- **Trick (Double-and-Add):** Left se right chalo: `new = prev * 2 + digit`.
- **Solved 1 (`1011`):** `1` -> `1*2+0=2` -> `2*2+1=5` -> `5*2+1=11` => **`11`**
- **Solved 2 (`11001`):** `1 -> 3 -> 6 -> 12 -> 25` => **`25`**

### C. Python Helpers

```python
def decimal_to_binary(n: int) -> str:
    if n == 0:
        return "0"
    binary = ""
    while n > 0:
        binary = str(n % 2) + binary
        n //= 2
    return binary


def binary_to_decimal(binary: str) -> int:
    decimal = 0
    for digit in binary:
        decimal = decimal * 2 + int(digit)
    return decimal
```

---

## Part 2: Binary Arithmetic

- **Addition:** `0+0=0`, `0+1=1`, `1+0=1`, `1+1=10` (`0` likho, `1` carry le jao).
  - _Solved:_ `1101` (`13`) + `101` (`5`) = **`10010`** (`18`)
- **Subtraction:** `0-0=0`, `1-0=1`, `1-1=0`, `0-1=1` (left se `1` borrow lo, jisse `0` ban jaata hai `10` i.e. `2`).
  - _Solved:_ `1100` (`12`) - `101` (`5`) = **`111`** (`7`)
- **Multiplication:** `1 * 1 = 1`, baaki sab `0`; shift karke add karo.
  - _Solved:_ `101` (`5`) \* `101` (`5`) = **`11001`** (`25`)
- **Division:** Decimal long division ki tarah divisor ko dividend ke prefix se compare karo (`0` ya `1` quotient bit).
  - _Solved:_ `1100` (`12`) / `10` (`2`) = **`110`** (`6`)

---

## Part 3: Octal Number System (Base 8)

- **Base:** `8` | **Allowed Digits:** `0` se `7`

### A. Conversions & Grouping

- **Decimal -> Octal:** `8` se divide karo, remainders neeche se upar padho (`100` -> `144`, `65` -> `101`).
- **Octal -> Decimal:** Left se right `new = prev * 8 + digit` (`144` -> `100`, `237` -> `159`).
- **Binary <-> Octal (3-Bit Group Trick):** Right se `3-3` bits ke groups banao (`4-2-1` weights):
  - `11111111` -> `011` (`3`) | `111` (`7`) | `111` (`7`) => **`377`**
  - `37` (Octal) -> `3` (`011`) + `7` (`111`) => **`011111`**
- **Octal Addition:** Sum `>= 8` ho to `sum - 8` likho aur `1` carry lo (`17 + 25` -> **`44`**).

### B. Python Helpers

```python
def decimal_to_octal(n: int) -> str:
    if n == 0:
        return "0"
    octal = ""
    while n > 0:
        octal = str(n % 8) + octal
        n //= 8
    return octal


def octal_to_decimal(octal: str) -> int:
    decimal = 0
    for digit in octal:
        decimal = decimal * 8 + int(digit)
    return decimal
```

---

## Part 4: Hexadecimal Number System (Base 16)

- **Base:** `16` | **Allowed Digits:** `0–9` aur `A–F` (`A=10, B=11, C=12, D=13, E=14, F=15`)

### A. Conversions & Grouping

- **Decimal -> Hex:** `16` se divide karo, `10–15` ko `A–F` likho, remainders neeche se upar padho (`255` -> `FF`, `26` -> `1A`).
- **Hex -> Decimal:** Left se right `new = prev * 16 + hex_digit_value` (`FF` -> `255`, `A5` -> `165`, `2F` -> `47`).
- **Binary <-> Hex (4-Bit Group Trick):** Right se `4-4` bits ke groups banao (`8-4-2-1` weights):
  - `101010` -> `0010` (`2`) | `1010` (`10 -> A`) => **`2A`**

### B. Python Helpers

```python
def decimal_to_hex(n: int) -> str:
    if n == 0:
        return "0"
    digits = "0123456789ABCDEF"
    hex_str = ""
    while n > 0:
        hex_str = digits[n % 16] + hex_str
        n //= 16
    return hex_str


def hex_to_decimal(hex_str: str) -> int:
    decimal = 0
    for digit in hex_str:
        decimal = decimal * 16 + int(digit, 16)
    return decimal
```

---

## Part 5: Cross-Base Shortcuts & Fractions

- **Octal <-> Hex (Binary Bridge Trick):** Octal ko `3-bit` binary mein badlo, phir `4-bit` groups mein regroup karke Hex nikalo (aur ulta).
- **Fractional Binary:** Point ke baad `0.5 (2^-1)`, `0.25 (2^-2)`, `0.125 (2^-3)` weights hote hain; decimal fraction ko binary mein badalne ke liye `2` se multiply karke integer part (`0` ya `1`) uthate jao.

---

## Part 6: Signed Numbers, Ranges & Encoding Basics

- **1's Complement:** Har bit ulta (`0 <-> 1`). Example (`4-bit`): `0101` (`5`) -> `1010`.
- **2's Complement:** 1's complement lo aur `+ 1` jodo (`-5` in `4-bit`: `0101` -> `1010 + 1` = `1011`).
  - **Subtraction Trick:** `A - B` ko `A + (2's complement of B)` se jodo (extra carry discard karke).
- **`n`-Bit Value Ranges:**
  - **Unsigned:** `0` se `(2^n) - 1` tak (`4-bit`: `0` se `15`).
  - **Signed (2's Complement):** `-2^(n-1)` se `(2^(n-1)) - 1` tak (`4-bit`: `-8` se `+7`).
- **BCD & ASCII:**
  - **BCD (Binary-Coded Decimal):** Har decimal digit (`0–9`) ko alag `4-bit` binary mein likhte hain (`25` -> `0010 0101`).
  - **ASCII:** Har character ka numeric code (`'A' = 65`, `'a' = 97`, `'0' = 48`).

---

## 20 Drill Questions (Unique Practice Set)

### 1. Decimal to Binary (`n = 18`)

- **Simple Meaning:** Decimal `18` ko base-2 (`0` aur `1`) mein likho.
- **Kaise Tackle Karein:** `18` ko `2` se divide karte jao aur remainders neeche se upar padho (ya `16 + 2` break karo).
- **Best Approach:** Repeated division by `2` / power-of-2 decomposition (`O(log2 n)` time, `O(log2 n)` space).
- **Hint:** `18 = 16 + 2` (`2^4 + 2^1`).
- **Output:** `10010`

### 2. Binary to Decimal (`b = "10101"`)

- **Simple Meaning:** Binary `"10101"` ki decimal value nikalo.
- **Kaise Tackle Karein:** Left se right `value = value * 2 + bit` chalaao.
- **Best Approach:** Double-and-add scan (`O(k)` time, `O(1)` space).
- **Hint:** `1 -> 2 -> 5 -> 10 -> 21`.
- **Output:** `21`

### 3. Decimal to Octal (`n = 83`)

- **Simple Meaning:** Decimal `83` ko base-8 (`0–7`) mein badlo.
- **Kaise Tackle Karein:** `83` ko `8` se divide karo aur remainders neeche se upar lo.
- **Best Approach:** Repeated division by `8` (`O(log8 n)` time, `O(log8 n)` space).
- **Hint:** `83 / 8 = 10` (`R=3`), `10 / 8 = 1` (`R=2`), `1 / 8 = 0` (`R=1`).
- **Output:** `123`

### 4. Octal to Decimal (`o = "237"`)

- **Simple Meaning:** Octal `"237"` ko decimal mein convert karo.
- **Kaise Tackle Karein:** Left se right `value = value * 8 + digit` lagao.
- **Best Approach:** Positional evaluation (`O(k)` time, `O(1)` space).
- **Hint:** `2*8+3 = 19`, phir `19*8+7`.
- **Output:** `159`

### 5. Decimal to Hexadecimal (`n = 300`)

- **Simple Meaning:** Decimal `300` ko base-16 (`0–9, A–F`) mein badlo.
- **Kaise Tackle Karein:** `16` se divide karo aur `10–15` ko `A–F` mein map karo.
- **Best Approach:** Repeated division by `16` (`O(log16 n)` time, `O(log16 n)` space).
- **Hint:** `300 / 16 = 18` (`R=12 -> C`), `18 / 16 = 1` (`R=2`), `1 / 16 = 0` (`R=1`).
- **Output:** `12C`

### 6. Hexadecimal to Decimal (`h = "B2"`)

- **Simple Meaning:** Hex `"B2"` ki decimal value batao (`B = 11`).
- **Kaise Tackle Karein:** `11 * 16 + 2` calculate karo.
- **Best Approach:** Base-16 positional evaluation (`O(k)` time, `O(1)` space).
- **Hint:** `11 * 16 = 176`, usmein `2` jodo.
- **Output:** `178`

### 7. Binary to Octal (`b = "110101"`)

- **Simple Meaning:** Binary `"110101"` ko octal mein badlo.
- **Kaise Tackle Karein:** Right se `3-3` bits ke group banao (`110` aur `101`) aur har group ko `0–7` mein likho.
- **Best Approach:** 3-bit grouping (`O(k)` time, `O(1)` space).
- **Hint:** `110` = `6`, `101` = `5`.
- **Output:** `65`

### 8. Octal to Binary (`o = "37"`)

- **Simple Meaning:** Octal `"37"` ko binary mein badlo.
- **Kaise Tackle Karein:** Har octal digit ko `3` bits mein expand karo (`3 -> 011`, `7 -> 111`).
- **Best Approach:** Direct 3-bit expansion (`O(k)` time, `O(k)` space).
- **Hint:** `011` aur `111` ko saath jodo.
- **Output:** `011111`

### 9. Binary to Hexadecimal (`b = "11110000"`)

- **Simple Meaning:** Binary `"11110000"` ko hexadecimal mein badlo.
- **Kaise Tackle Karein:** Right se `4-4` bits ke group banao (`1111` aur `0000`) aur `0–F` mein convert karo.
- **Best Approach:** 4-bit grouping (`O(k)` time, `O(1)` space).
- **Hint:** `1111` = `15` (`F`), `0000` = `0`.
- **Output:** `F0`

### 10. Hexadecimal to Binary (`h = "1C"`)

- **Simple Meaning:** Hex `"1C"` ko `8`-bit binary mein badlo.
- **Kaise Tackle Karein:** `1` (`0001`) aur `C` (`12 -> 1100`) ko `4`-bit blocks mein likho.
- **Best Approach:** Direct 4-bit nibble expansion (`O(k)` time, `O(k)` space).
- **Hint:** `0001` + `1100`.
- **Output:** `00011100`

### 11. Octal to Hexadecimal (`o = "75"`)

- **Simple Meaning:** Octal `"75"` ko hexadecimal mein badlo.
- **Kaise Tackle Karein:** Pehle octal se `3`-bit binary (`111101`) banao, phir `4`-bit groups (`0011` aur `1101`) se hex nikalo.
- **Best Approach:** Binary bridge (`Octal -> Binary -> Hex`) (`O(k)` time, `O(k)` space).
- **Hint:** `0011` = `3`, `1101` = `13` (`D`).
- **Output:** `3D`

### 12. Hexadecimal to Octal (`h = "1A"`)

- **Simple Meaning:** Hex `"1A"` ko octal mein badlo.
- **Kaise Tackle Karein:** `1A` -> binary `00011010` -> `3`-bit groups (`011` (`3`) aur `010` (`2`)).
- **Best Approach:** Binary bridge (`Hex -> Binary -> Octal`) (`O(k)` time, `O(k)` space).
- **Hint:** `26` decimal ko `8` se divide karke bhi cross-check kar sakte ho.
- **Output:** `32`

### 13. Binary Addition (`"1011" + "110"`)

- **Simple Meaning:** `11 + 6` ko binary mein jodo.
- **Kaise Tackle Karein:** Rightmost bit se add karo; `1 + 1 = 10` (`0` likho, `1` carry bhejo).
- **Best Approach:** Bitwise carry addition (`O(k)` time, `O(1)` space).
- **Hint:** `11 + 6 = 17` -> `16 + 1`.
- **Output:** `10001`

### 14. Binary Subtraction (`"1010" - "111"`)

- **Simple Meaning:** `10 - 7` ko binary mein ghatao.
- **Kaise Tackle Karein:** `0 - 1` aaye to left bit se borrow lo (`10 - 1 = 1`).
- **Best Approach:** Bitwise borrow subtraction (`O(k)` time, `O(1)` space).
- **Hint:** `10 - 7 = 3` -> `2 + 1`.
- **Output:** `11`

### 15. Binary Multiplication (`"110" * "11"`)

- **Simple Meaning:** `6 * 3` ko binary mein multiply karo.
- **Kaise Tackle Karein:** `1 * 1 = 1`, baaki `0`; shifted rows (`110` aur `1100`) ko binary addition se jodo.
- **Best Approach:** Shift-and-add (`O(k^2)` time, `O(k)` space).
- **Hint:** `6 * 3 = 18` -> `16 + 2`.
- **Output:** `10010`

### 16. Binary Division (`"1100" / "10"`)

- **Simple Meaning:** `12 / 2` ka binary quotient nikalo.
- **Kaise Tackle Karein:** Divisor (`10`) ko dividend ke prefix se compare karke shift subtraction karo.
- **Best Approach:** Binary long division (`O(k^2)` time, `O(k)` space).
- **Hint:** `12 / 2 = 6` -> `4 + 2`.
- **Output:** `110`

### 17. 2's Complement for Negative Number (`n = 6` in `4` bits)

- **Simple Meaning:** `4`-bit mein `-6` ka 2's complement representation nikalo.
- **Kaise Tackle Karein:** `6` (`0110`) ka 1's complement (`1001`) lo aur usmein `1` jodo.
- **Best Approach:** Invert bits and add `1` (`O(k)` time, `O(1)` space).
- **Hint:** `1001 + 1`.
- **Output:** `1010`

### 18. Binary Fraction to Decimal (`"0.101"`)

- **Simple Meaning:** Fractional binary `"0.101"` ki decimal value nikalo.
- **Kaise Tackle Karein:** Point ke baad weights `1/2` (`0.5`), `1/4` (`0.25`), `1/8` (`0.125`) hote hain.
- **Best Approach:** Fractional positional sum (`O(k)` time, `O(1)` space).
- **Hint:** `1*(0.5) + 0*(0.25) + 1*(0.125)`.
- **Output:** `0.625`

### 19. Signed `n`-Bit Range (`n = 8`)

- **Simple Meaning:** `8`-bit signed (2's complement) integer ki minimum aur maximum value batao.
- **Kaise Tackle Karein:** Range `-2^(n-1)` se `(2^(n-1)) - 1` hoti hai.
- **Best Approach:** Power-of-two formula (`O(1)` time, `O(1)` space).
- **Hint:** `2^7 = 128`.
- **Output:** `-128 to 127`

### 20. Decimal to BCD (`n = 49`)

- **Simple Meaning:** Decimal `49` ko Binary-Coded Decimal (BCD) mein likho.
- **Kaise Tackle Karein:** Har decimal digit (`4` aur `9`) ko alag-alag `4`-bit binary mein convert karke saath likho.
- **Best Approach:** Per-digit 4-bit nibble mapping (`O(d)` time where `d` is digits, `O(d)` space).
- **Hint:** `4` = `0100`, `9` = `1001`.
- **Output:** `0100 1001`
