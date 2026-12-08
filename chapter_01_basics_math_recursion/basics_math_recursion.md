# Chapter 1: Basics, Math, Recursion & Complexity

> **20 Questions — Complete Drill Set (Basics + Interview High-Yield)**

---

## Topic Concept (Simple Way)

- **Data Structure & Algorithm:** Data structure batata hai ki data memory mein kaise rakha hai; algorithm batata hai ki us par kaam kaise karna hai.
- **Time & Space Complexity:** Input badhne par steps kitni tezi se badhte hain (`O(1)` instant, `O(log n)` aadha-aadha karke, `O(n)` linear, `O(n^2)` nested loop) aur extra memory kitni lagti hai.
- **Recursion:** Badi problem ko uske chhote roop mein todna jab tak ek base case (rukne ki jagah) na aa jaaye.

---

## Best Approach Rule for Chapter 1

- **Math First:** Formula ya math property dikhe to loop ke bajay `O(1)` / `O(sqrt n)` / `O(log n)` math approach best hoti hai.
- **Recursion Smartly:** Recursion tab best hai jab problem naturally chhote sub-problems mein toot rahi ho aur base case clear ho.

---

## 20 Drill Questions

### 1. Sum of First N Numbers (`n = 6`)

- **Simple Meaning:** 1 se 6 tak sabhi numbers ka total nikalo.
- **Kaise Tackle Karein:** `1+2+3+4+5+6` loop se jod sakte ho, par formula `n*(n+1)//2` seedha answer deta hai.
- **Best Approach:** Arithmetic formula (`O(1)` time, `O(1)` space) — fast aur clean.
- **Hint:** `6 * 7 // 2` lagao.
- **Output:** `21`

### 2. Sum of First N Even Numbers (`n = 4`)

- **Simple Meaning:** Pehle 4 even numbers (`2, 4, 6, 8`) ka sum nikalo.
- **Kaise Tackle Karein:** `2 * (1 + 2 + 3 + 4)` likh kar dekho.
- **Best Approach:** `n * (n + 1)` formula (`O(1)` time, `O(1)` space).
- **Hint:** Sum of first `n` natural numbers ko 2 se multiply karo.
- **Output:** `20`

### 3. Sum of First N Odd Numbers (`n = 4`)

- **Simple Meaning:** Pehle 4 odd numbers (`1, 3, 5, 7`) ka sum nikalo.
- **Kaise Tackle Karein:** `1 + 2 + 3 + 4` likh kar dekho.
- **Best Approach:** `n * n` formula (`O(1)` time, `O(1)` space).
- **Hint:** `4 * 4` lago.
- **Output:** `16`

### 4. Sum of Squares of First N Numbers (`n = 3`)

- **Simple Meaning:** `1^2 + 2^2 + 3^2` ka total nikalo.
- **Kaise Tackle Karein:** `1 + 4 + 9` ko series formula `n*(n+1)*(2n+1)//6` se compare karo.
- **Best Approach:** Square-sum formula (`O(1)` time, `O(1)` space) jab `n` bada ho.
- **Hint:** `3 * 4 * 7 // 6` calculate karo.
- **Output:** `14`

### 5. Factorial (`n = 4`)

- **Simple Meaning:** `4 * 3 * 2 * 1` nikalo.
- **Kaise Tackle Karein:** `fact(n) = n * fact(n - 1)`, rukne ka point `n <= 1` par `1` return.
- **Best Approach:** Iterative loop (`O(1)` space) jab stack depth bachani ho; recursion jab tree/backtracking base banana ho.
- **Hint:** `4 * 3 * 2 * 1`.
- **Output:** `24`

### 6. Sum of Digits (`x = 987`)

- **Simple Meaning:** Number ke har digit ko alag karke jodo (`9 + 8 + 7`).
- **Kaise Tackle Karein:** Last digit ke liye `% 10` aur digit hatane ke liye `// 10` chalao jab tak number `0` na ho jaaye.
- **Best Approach:** Modulo & floor division loop (`O(log10 x)` time, `O(1)` space).
- **Hint:** `7 + 8 + 9`.
- **Output:** `24`

### 7. Count Digits (`x = 50420`)

- **Simple Meaning:** Batayo number mein kul kitne digits hain (`0` ke liye `1` digit maano).
- **Kaise Tackle Karein:** Har step mein `x //= 10` karo aur counter badhao.
- **Best Approach:** Iterative division (`O(log10 x)` time, `O(1)` space), `x == 0` handle karte hue.
- **Hint:** `50420` mein 5 digits hain.
- **Output:** `5`

### 8. Palindrome Number (`x = 1221`)

- **Simple Meaning:** Aage aur peeche se padhne par number same hai ya nahi.
- **Kaise Tackle Karein:** Number ko reverse karke original number se match karo (negative numbers palindrome nahi hote).
- **Best Approach:** Half ya full integer reversal (`O(log10 x)` time, `O(1)` space).
- **Hint:** Reverse of `1221` is `1221`.
- **Output:** `true`

### 9. Check Prime (`n = 37`)

- **Simple Meaning:** Kya `37` sirf `1` aur khud se divide hota hai?
- **Kaise Tackle Karein:** `2` se `sqrt(n)` tak check karo ki koi number `n` ko poora divide (`% == 0`) karta hai ya nahi.
- **Best Approach:** `i * i <= n` tak check (`O(sqrt n)` time, `O(1)` space).
- **Hint:** `sqrt(37)` lagbhag `6.08` hai, `2..6` tak check karo.
- **Output:** `true`

### 10. GCD of Two Numbers (`a = 24, b = 36`)

- **Simple Meaning:** Sabse bada number jo `24` aur `36` dono ko poora divide kare.
- **Kaise Tackle Karein:** Bade number ko chhote se divide karke remainder lo jab tak remainder `0` na ho.
- **Best Approach:** Euclidean algorithm (`O(log(min(a, b)))` time, `O(1)` space).
- **Hint:** `(24, 36) -> (36, 24) -> (24, 12) -> (12, 0)`.
- **Output:** `12`

### 11. Fibonacci Term (`n = 7`, series `0, 1, 1, 2, 3, 5, 8, 13...`)

- **Simple Meaning:** 7th position (0-indexed) par kaun sa Fibonacci number hai?
- **Kaise Tackle Karein:** Pehle do numbers se aage badho: agla number = pichle do numbers ka sum.
- **Best Approach:** Two-variable iterative loop (`O(n)` time, `O(1)` space) — naive recursion `O(2^n)` se kaafi behtar.
- **Hint:** `5 + 8 = 13`.
- **Output:** `13`

### 12. Reverse an Integer (`x = -123`)

- **Simple Meaning:** Number ke digits ko ulta karo aur sign (`+` ya `-`) wahi rakho; agar 32-bit integer limit se bahar jaaye to `0` return karo.
- **Kaise Tackle Karein:** Last digit (`x % 10`) nikal kar `rev = rev * 10 + digit` mein jodte jao, aur har step pe overflow check karo.
- **Best Approach:** Digit extraction with overflow check (`O(log10 x)` time, `O(1)` space).
- **Hint:** Python/C++ mein negative modulo ka dhyaan rakho; `-123` ka `-321` banega.
- **Output:** `-321`

### 13. Armstrong Number (`n = 153`)

- **Simple Meaning:** Kya number ke har digit ko (total digits ki power) se raise karke jodne par wahi number wapas milta hai?
- **Kaise Tackle Karein:** Pehle total digits `k` count karo, phir har digit ka `digit^k` nikal kar sum karo.
- **Best Approach:** Count digits + power sum loop (`O(log10 n)` time, `O(1)` space).
- **Hint:** `1^3 + 5^3 + 3^3 = 1 + 125 + 27 = 153`.
- **Output:** `true`

### 14. Print All Divisors of a Number (`n = 36`)

- **Simple Meaning:** `36` ko poora divide karne wale sabhi numbers nikalo.
- **Kaise Tackle Karein:** `1` se `sqrt(n)` tak loop chalao; agar `i` divide karta hai, to `i` aur `n // i` dono divisors hain.
- **Best Approach:** Square-root factor pair traversal (`O(sqrt n)` time, `O(1)` auxiliary space).
- **Hint:** `(1, 36), (2, 18), (3, 12), (4, 9), (6, 6)` — `6` ko do baar mat lena.
- **Output:** `[1, 2, 3, 4, 6, 9, 12, 18, 36]`

### 15. LCM of Two Numbers (`a = 12, b = 18`)

- **Simple Meaning:** Sabse chhota positive number jo `12` aur `18` dono ke table mein aata ho.
- **Kaise Tackle Karein:** Multiple dhoondhne ke bajay direct formula lagao: `LCM(a, b) = (a * b) // GCD(a, b)`.
- **Best Approach:** Euclidean GCD-based formula (`O(log(min(a, b)))` time, `O(1)` space).
- **Hint:** Overflow bachane ke liye pehle `(a // gcd(a, b)) * b` karo (`(12 // 6) * 18`).
- **Output:** `36`

### 16. Power of Two (`n = 16`)

- **Simple Meaning:** Kya `n` ko `2^x` ke roop mein likha ja sakta hai?
- **Kaise Tackle Karein:** Jab tak `n` `2` se poora divide hota hai (`n % 2 == 0`), tab tak `n //= 2` karte jao; end mein agar `n == 1` bache to power of two hai (`n <= 0` ke liye `false`).
- **Best Approach:** Repeated division by 2 (`O(log2 n)` time, `O(1)` space).
- **Hint:** `16 -> 8 -> 4 -> 2 -> 1`, last mein `1` bacha to `true`.
- **Output:** `true`

### 17. Power of a Number (`x = 2, n = 10`)

- **Simple Meaning:** `x` ki power `n` (`x^n`) nikalo (negative power ke liye `1 / x^(-n)`).
- **Kaise Tackle Karein:** Recursion ya loop se `x` ko `n` baar multiply karo (`pow(x, n) = x * pow(x, n - 1)`), base case `n == 0` par `1` return.
- **Best Approach:** Recursive / iterative multiplication (`O(n)` time, `O(n)` call stack for recursion or `O(1)` space for iterative).
- **Hint:** `2^0 = 1`, `2^1 = 2`, ..., `2^10 = 1024`.
- **Output:** `1024`

### 18. Count Trailing Zeros in Factorial (`n = 25`)

- **Simple Meaning:** `25!` ke end mein kitne zeros aayenge? (Bina factorial calculate kiye).
- **Kaise Tackle Karein:** Zero `2 * 5` se banta hai; `2` bahut hote hain, isliye bas `5` ke factors count karo: `n//5 + n//25 + n//125...`.
- **Best Approach:** Multiples of 5 division loop (`O(log5 n)` time, `O(1)` space).
- **Hint:** `25 // 5 + 25 // 25` (`5 + 1`).
- **Output:** `6`

### 19. Sieve of Eratosthenes — Count Primes Less Than N (`n = 20`)

- **Simple Meaning:** `20` se chhote kitne prime numbers hain, ek saath nikalo.
- **Kaise Tackle Karein:** Ek boolean array banao aur `2` se `sqrt(n)` tak har prime ke multiples ko `false` mark karte jao.
- **Best Approach:** Sieve of Eratosthenes (`O(n log log n)` time, `O(n)` space).
- **Hint:** `20` se chhote primes: `2, 3, 5, 7, 11, 13, 17, 19`.
- **Output:** `8`


---

## Interview Pro-Tips (Chapter 1 Ke Liye)

- **Constraints dekh kar complexity guess karo:** Agar interview mein `N <= 10^9` ya `10^18` diya hai, to `O(N)` loop **TLE (Time Limit Exceeded)** dega — wahan pakka `O(log N)` ya `O(1)` math/bit logic lagega.
- **Modulo Arithmetic (`10^9 + 7`):** Bade factorial ya power questions mein interviewer aksar answer `% 1000000007` mein maangta hai taaki integer overflow na ho.
