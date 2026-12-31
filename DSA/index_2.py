from collections import Counter, defaultdict
import math

def reverse(s: str) -> str:
    return s[::-1]

def is_palindrome(s: str) -> bool:
    return s == s[::-1]

def count_vow(s: str) -> int:
    vowels = set("aeiouAEIOU")
    return sum(1 for ch in s if ch in vowels)

def count_con(s: str) -> int:
    vowels = set("aeiouAEIOU")
    return sum(1 for ch in s if ch.isalpha() and ch not in vowels)

def remove_spaces(s: str) -> str:
    return s.replace(" ", "")

def capitalize(s: str) -> str:
    return " ".join(w.capitalize() for w in s.split(" "))

def is_anagram(a: str, b: str) -> bool:
    return Counter(a) == Counter(b)

def first_char(s: str) -> str | None:
    counts = Counter(s)
    for ch in s:
        if counts[ch] == 1:
            return ch 
    return None 

def char_freq(s: str) -> dict[str, int]:
    freq: dict[str, int] = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1 
    return freq

def most_freq_char(s: str) -> str | None:
    if not s:
        return None
    freq = Counter(s)
    return max(freq, key=freq.get)




def dedup_chars(s: str) -> str:
    seen: set[str] = set()
    out: list[str] = []
    for ch in s:
        if ch not in seen:
            seen.add(ch)
            out.append(ch)
    return "".join(out)

def is_all_digits(s: str) -> bool:
    return s.isdigit()

def sum_list(nums: list[int]) -> int:
    total = 0
    for x in nums:
        total += x 
    return total

def max_list(nums: list[int]) -> int:
    best = nums[0]
    for x in nums[1:]:
        if x > best:
            best = x 
    return best 

def second_largest(nums: list[int]) -> int | None:
    first = second = None 
    for x in nums:
        if first is None or x > first:
            second = first
            first = x 
        elif x !=first and (second is None or x > second):
            second = x 
    return second

def min_list(nums: list[int]) -> int:
    best = nums[0]
    for x in nums[1:]:
        if x < best:
            best = x 
    return best 

def reverse_list(nums: list[int]) -> list[int]:
    return nums[::-1]

def even_nums(nums: list[int]) -> list[int]:
    return [x for x in nums if x % 2 == 0]

def dedup_list(nums: list[int]) -> list[int]:
    seen: set[int] = set()
    out: list[int] = []
    for x in nums:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out 

def count_elements(nums: list[int]) -> dict[int, int]:
    return dict(Counter(nums))

def rotate_right(nums: list[int], k: int) -> list[int]:
    if not nums:
        return []
    k %= len(nums)
    return nums[-k:] + nums[:-k] if k else nums[:]

def marge_sorted(a: list[int], b: list[int]) -> list[int]:
    i = j = 0
    out: list[int] = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            out.append(a[i])
            i += 1 
        else:
            out.append(b[j])
            j += 1 
    out.extend(a[i:])
    out.extend(b[j:])
    return out 

def flatten(nested: list[list[int]]) -> list[int]:
    return [x for sub in nested for x in sub]

def missing_num(nums: list[int]) -> int:
    n = len(nums) + 1 
    expected = n * (n + 1) // 2 
    return expected - sum(nums)

def move_zero(nums: list[int]) -> list[int]:
    out = [x for x in nums if x != 0]
    out.extend([0]) * (len(nums)) - len(out())
    return out 

def is_sorted(nums: list[int]) -> bool:
    return all(nums[i] <= nums[i + 1] for i in range(len(nums) - 1))

def two_sum(nums: list[int], target: int) -> list[int]:
    seen: dict[int, int] = {}
    for i, x in enumerate(nums):
        need = target - x 
        if need in seen:
            return [seen[need], i]
        seen[x] = i 
    return []

def find_duplicates(nums: list[int]) -> list[int]:
    seen: set[int] = set()
    dups: list[int] = []
    seen_dups: set[int] = set()
    for x in nums:
        if x in seen and x not in seen_dups:
            dups.append(x)
            seen_dups.add(x)
        seen.add(x)
    return dups 

def common(a: list[int], b: list[int]) -> list[int]:
    set_b = set(b)
    seen: set[int] = set()
    out: list[int] = []
    for x in a:
        if x in set_b and x not in seen:
            seen.add(x)
            out.append(x)
    return out 

def group(words: list[str]) -> dict[int, list[str]]:
    groups: dict[int, list[str]] = defaultdict(list)
    for w in words:
        groups[len(w)].append(w)
    return dict(groups)

def invert(d: dict) -> dict:
    return {v: k for k, v in d.items()}

def merge(a: dict[str, int], b: dict[str, int]) -> dict[str, int]:
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + v 
    return out 

def word_f(s: str) -> dict[str, int]:
    return dict(Counter(s.split()))

def max_value(d: dict[str, int]) -> str | None:
    if not d:
        return None 
    return max(d, key=d.get)

def factorial(n: int) -> int:
    res = 1 
    for i in range(2, n + 1):
        res *= i 
    return res 

def fibonacci(n: int = 8) -> list[int]:
    seq = [0, 1]
    while len(seq) < n:
        seq.append(seq[-1] + seq[-2])
    return seq[:n]

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(math.isqrt(n)) + 1):
        if n % i == 0:
            return False
    return True 

def fizzbuzz(n: int = 15) -> list[str]:
    out: list[str] = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            out.append("FizzBuzz")
        elif i % 3 == 0:
            out.append("Fizz")
        elif i % 5 == 0:
            out.append("Buzz")
        else:
            out.append(str(i))
    return out

def sum_digits(n: int) -> int:
    n = abs(n)
    total = 0 
    while n > 0:
        total += n % 10 
        n //= 10 
    return total

def reverse_int(n: int) -> int:
    sign = -1 if n < 0 else 1 
    n = abs(n)
    rev = 0 
    while n > 0:
        rev = rev * 10 + n % 10 
        n //= 10
    return sign * rev 

def is_pal_int(n: int) -> bool:
    if n < 0:
        return False
    return n == reverse_int(n)

def gcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b 
    return abs(a)


# 43. Remove duplicates from a sorted list, return new length
def remove_dups_sorted(nums: list[int]) -> int:
    # Time: O(n), Space: O(1)
    if not nums:
        return 0
    write = 1
    for read in range(1, len(nums)):
        if nums[read] != nums[write - 1]:
            nums[write] = nums[read]
            write += 1
    return write


# 44. Pair with a given sum in a sorted list
def pair_sum_sorted(nums: list[int], target: int) -> tuple[int, int] | None:
    # Time: O(n), Space: O(1)
    left, right = 0, len(nums) - 1
    while left < right:
        s = nums[left] + nums[right]
        if s == target:
            return (nums[left], nums[right])
        if s < target:
            left += 1
        else:
            right -= 1
    return None


# 45. Maximum sum of any k consecutive numbers
def max_subarray_k(nums: list[int], k: int = 3) -> int | None:
    # Time: O(n), Space: O(1)
    if k <= 0 or len(nums) < k:
        return None
    window = sum(nums[:k])
    best = window
    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]
        if window > best:
            best = window
    return best


# 46. Valid parentheses
def is_valid_parens(s: str) -> bool:
    # Time: O(n), Space: O(n)
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []
    for ch in s:
        if ch in pairs:
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
        else:
            stack.append(ch)
    return not stack


# 47. Reverse a string using a stack
def reverse_with_stack(s: str) -> str:
    # Time: O(n), Space: O(n)
    stack = list(s)
    out: list[str] = []
    while stack:
        out.append(stack.pop())
    return "".join(out)


# 48. Recursive sum of a list
def recursive_sum(nums: list[int]) -> int:
    # Time: O(n), Space: O(n) call stack
    if not nums:
        return 0
    return nums[0] + recursive_sum(nums[1:])


# 49. Binary search (return the index)
def binary_search(nums: list[int], target: int) -> int:
    # Time: O(log n), Space: O(1)
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


# 50. Big-O summary for #27, #19, and #49
BIG_O_50 = {
    "27_two_sum": "O(n)",
    "19_dedup_list": "O(n)",
    "49_binary_search": "O(log n)",
}