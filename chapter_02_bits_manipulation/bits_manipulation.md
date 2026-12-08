# Chapter 2: Bit Manipulation — Basics to Core Drills

# Bitwise Operators — Rules, Examples & When to Use

Bitwise operators numbers ke decimal value ke bajay unki **binary (`0` aur `1`) bits** par bit-by-bit kaam karte hain.

---

## 1. Quick Reference Table

| Operator | Name        | Bit Rule                                      | Example (`5` = `0101`, `3` = `0011`) | Kab Aur Kis Condition Mein Use Karein                                                    |
| :------- | :---------- | :-------------------------------------------- | :----------------------------------- | :--------------------------------------------------------------------------------------- |
| **`&`**  | Bitwise AND | Dono `1` hon to `1`, warna `0`                | `5 & 3` = `0001` (`1`)               | Even/Odd check (`n & 1`), `i`-th bit check (`n & (1 << i)`), bits mask/clear karna       |
| **`\|`** | Bitwise OR  | Kam se kam ek `1` ho to `1`                   | `5 \| 3` = `0111` (`7`)              | Kisi bit ko `1` (set) karna (`n \| (1 << i)`), flags/permissions combine karna           |
| **`^`**  | Bitwise XOR | Dono **alag** hon to `1`, **same** hon to `0` | `5 ^ 3` = `0110` (`6`)               | Bit toggle (`n ^ (1 << i)`), duplicate/pair cancel (`a ^ a = 0`), unique element nikalna |
| **`~`**  | Bitwise NOT | Har bit ulta (`0 -> 1`, `1 -> 0`)             | `~5` = `-6` (Python `-(n + 1)`)      | Bitwise mask ulta karna (`~(1 << i)` se `i`-th bit `0` aur baaki `1` banana)             |
| **`<<`** | Left Shift  | Bits left khiskao, right mein `0` bharo       | `5 << 1` = `1010` (`10`)             | `2^k` se multiply karna (`x * (2**k)`), bit mask `1 << i` banana                         |
| **`>>`** | Right Shift | Bits right khiskao, rightmost bits bahar      | `5 >> 1` = `0010` (`2`)              | Non-negative number ko `2^k` se floor-divide karna, bits shift karke scan karna          |

---

## 2. Har Operator Ko Kab Aur Kis Condition Mein Use Karein?

### `&` (AND) — Check Ya Mask Karne Ki Condition

- **Kab use karein:** Jab kisi specific bit ki value jaanni ho ya sirf chahe gaye bits ko rakhna/clear karna ho.
- **Conditions:**
  - **Odd / Even check:** LSB (`2^0`) odd ke liye `1` aur even ke liye `0` hoti hai (`7 & 1` -> `1` Odd, `6 & 1` -> `0` Even).
  - **Power of two check:** `n > 0 and (n & (n - 1)) == 0` (`16 & 15` = `0`).

### `|` (OR) — Force Karke `1` (Set) Karne Ki Condition

- **Kab use karein:** Jab kisi bit ko `0` ho ya `1`, har haal mein `1` set karna ho aur baaki bits same rahein.
- **Conditions:**
  - **Set `i`-th bit:** `10 | (1 << 0)` (`1010 | 0001` = `1011` -> `11`).
  - **Flags combine karna:** Permissions ya states ko ek number mein add karna.

### `^` (XOR) — Flip Ya Pair Cancel Karne Ki Condition

- **Kab use karein:** Jab do bits ke **different vs same** hone se matlab ho — ya matching pairs ko `0` karke single unique value nikalni ho.
- **Conditions:**
  - **Toggle `i`-th bit:** `10 ^ (1 << 1)` (`1010 ^ 0010` = `1000` -> `8`).
  - **Single number in pairs:** Kyunki `x ^ x = 0` aur `x ^ 0 = x`, pairs cancel ho jaate hain.

### `~` (NOT) — Ulta Mask Banane Ki Condition

- **Kab use karein:** Jab kisi ek position par `0` aur baaki jagah `1` chahiye (`&` ke saath mask banate waqt).
- **Conditions:**
  - **Clear `i`-th bit:** `13 & ~(1 << 2)` se `2`-nd bit `0` ho jaati hai (`1101 & 1011` = `1001` -> `9`).
  - **Note:** Python mein `~x` ka signed decimal result `-(x + 1)` aata hai.

### `<<` (Left Shift) — `2^k` Se Multiply Ya Mask Banane Ki Condition

- **Kab use karein:** Jab `2^k` se multiply karna ho ya bit position `i` par `1` lana ho.
- **Conditions:**
  - **Mask banana:** `1 << i` se `i`-th position par `1` aata hai.
  - **Multiply by `2^k`:** `3 << 2` = `3 * 4` = `12`.

### `>>` (Right Shift) — `2^k` Se Divide Ya Bits Scan Karne Ki Condition

- **Kab use karein:** Jab non-negative number ko `2^k` se floor-divide karna ho ya loop mein bits ko right shift karke check karna ho.
- **Conditions:**
  - **Divide by `2`:** `14 >> 1` = `7` (`14 // 2`), `14 >> 2` = `3`.
  - **Bit scan loop:** Har step mein `n >>= 1` karke agla bit check karna.

---

## 3. Python Example

```python
x = 5   # 0101
y = 3   # 0011

print(x & y)   # 1  (0001)
print(x | y)   # 7  (0111)
print(x ^ y)   # 6  (0110)
print(~x)      # -6
print(x << 1)  # 10 (1010 -> 5 * 2)
print(x >> 1)  # 2  (0010 -> 5 // 2)


## How to Approach Bit Problems

1. Number ko 4-bit ya 8-bit binary mein likh kar dry run karo.
2. Check karo ki kaun sa operator (`&`, `|`, `^`, `<<`, `>>`) exact kaam karta hai.
3. Signed/negative numbers aur `0` ko edge case ki tarah hamesha test karo.

---

## Drills (Basics First)

### 1. Check Even or Odd Using Bitwise AND (`n = 7`)

- **Simple Meaning:** Bina `% 2` kiye batao ki `n` even hai ya odd.
- **Kaise Tackle Karein:** Binary mein sabse right wali bit (LSB, `2^0`) odd numbers ke liye `1` aur even ke liye `0` hoti hai.
- **Best Approach:** `(n & 1) == 0` -> Even, `(n & 1) == 1` -> Odd (`O(1)` time, `O(1)` space).
- **Hint:** `7` (`0111`) aur `1` (`0001`) ka `&` lo.
- **Output:** `Odd`

### 2. Left Shift & Right Shift Basics (`x = 5`)

- **Simple Meaning:** `x << k` aur `x >> k` ka mathematical matlab samjho.
- **Kaise Tackle Karein:** Left shift by `k` multiplies by `2^k`; right shift by `k` floor-divides by `2^k` (for non-negative `x`).
- **Best Approach:** Direct shift (`O(1)` time, `O(1)` space).
- **Hint:** `5` (`0101`): `5 << 1` -> `10` (`1010`), `5 >> 1` -> `2` (`0010`).
- **Output:** `10` and `2`

### 3. Get `i`-th Bit (`n = 13`, `i = 2`, 0-indexed from right)

- **Simple Meaning:** `n` ke binary mein position `i` par `0` hai ya `1`?
- **Kaise Tackle Karein:** `1 << i` se mask banao aur `n` ke saath `&` karo; non-zero aaye to bit `1` hai, warna `0`.
- **Best Approach:** `(n & (1 << i)) != 0` (`O(1)` time, `O(1)` space).
- **Hint:** `13` (`1101`), `i = 2`: `1 << 2` is `4` (`0100`), `13 & 4` is `4` (`!= 0`).
- **Output:** `1`

### 4. Set `i`-th Bit to `1` (`n = 10`, `i = 0`, 0-indexed from right)

- **Simple Meaning:** `n` ki `i`-th bit ko force karke `1` banao (baaki bits same rahein).
- **Kaise Tackle Karein:** `1 | anything` hamesha `1` deta hai, isliye `|` (OR) use karo.
- **Best Approach:** `n | (1 << i)` (`O(1)` time, `O(1)` space).
- **Hint:** `10` (`1010`) `| (1 << 0)` (`0001`) = `1011` (`11`).
- **Output:** `11`

### 5. Clear `i`-th Bit to `0` (`n = 13`, `i = 2`, 0-indexed from right)

- **Simple Meaning:** `n` ki `i`-th bit ko `0` banao (baaki bits same rahein).
- **Kaise Tackle Karein:** `~(1 << i)` se sirf `i`-th position par `0` aur baaki jagah `1` wala mask banao, phir `&` karo.
- **Best Approach:** `n & ~(1 << i)` (`O(1)` time, `O(1)` space).
- **Hint:** `13` (`1101`) `& ~(1 << 2)` (`1011`) = `1001` (`9`).
- **Output:** `9`

### 6. Toggle `i`-th Bit (`n = 10`, `i = 1`, 0-indexed from right)

- **Simple Meaning:** `i`-th bit `0` ho to `1` karo, `1` ho to `0` karo.
- **Kaise Tackle Karein:** `^ 1` bit ko flip karta hai aur `^ 0` same rakhta hai.
- **Best Approach:** `n ^ (1 << i)` (`O(1)` time, `O(1)` space).
- **Hint:** `10` (`1010`) `^ (1 << 1)` (`0010`) = `1000` (`8`).
- **Output:** `8`

### 7. Power of Two Using Bits (`n = 16`)

- **Simple Meaning:** Kya `n` (`> 0`) `2` ki power hai?
- **Kaise Tackle Karein:** Power of two ke binary mein sirf ek `1` hota hai; `n - 1` us `1` ko `0` aur uske right ke `0`s ko `1` kar deta hai, isliye `n & (n - 1)` `0` aata hai.
- **Best Approach:** `n > 0 and (n & (n - 1)) == 0` (`O(1)` time, `O(1)` space).
- **Hint:** `16` (`10000`) `&` `15` (`01111`) = `0`.
- **Output:** `True`

### 8. Count Set Bits / Hamming Weight (`n = 13`)

- **Simple Meaning:** `n` ke binary mein total kitne `1`s hain?
- **Kaise Tackle Karein:** Brian Kernighan's trick: `n = n & (n - 1)` har step mein rightmost set bit (`1`) ko gayab karta hai jab tak `n > 0` rahe.
- **Best Approach:** Kernighan's loop (`O(k)` time jahan `k` set bits hain, `O(1)` space).
- **Hint:** `13` (`1101`) -> `12` (`1100`) -> `8` (`1000`) -> `0` (3 steps).
- **Output:** `3`

### 9. Single Number — Every Element Twice Except One (`arr = [4, 1, 2, 1, 2]`)

- **Simple Meaning:** Jo element sirf ek baar aaya hai, wo dhoondo.
- **Kaise Tackle Karein:** `a ^ a = 0` aur `a ^ 0 = a` — saare numbers ko XOR kar doge to pairs cancel ho jayenge aur unique number bachega.
- **Best Approach:** Running XOR (`O(n)` time, `O(1)` space).
- **Hint:** `1 ^ 1 = 0`, `2 ^ 2 = 0`, bacha `4`.
- **Output:** `4`

### 10. Fast Exponentiation / `pow(x, n)` (`x = 2, n = 10`)

- **Simple Meaning:** `x^n` ko `O(log n)` time mein calculate karo.
- **Kaise Tackle Karein:** Exponent `n` ki bits scan karo: jab `n` ki LSB `1` ho (`n & 1`), `ans *= x`; phir `x *= x` aur `n >>= 1`.
- **Best Approach:** Iterative Binary Exponentiation (`O(log n)` time, `O(1)` space).
- **Hint:** `10` in binary is `1010` -> `2^8 * 2^2 = 1024`.
- **Output:** `1024`
```
