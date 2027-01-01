from collections import Counter, defaultdict
import math

def reverse(s: str) -> str:
    return s[::-1]

def is_palindrome(s: str) -> bool:
    return s == s[::-1]

def count_vow(s: str) -> str:
    vowels = set("aeiouAEIOU")
    return sum(1 for ch in s if ch in vowels)

def count_vow(s: str) -> str:
    vowels = set("aeiouAEIOU")
    return sum(1 for ch in s if ch.isalpha() and ch not in vowels)

def remove_spaces(s: str) -> str:
    return s.replace(" ", "")

def capitalize(s: str) -> str:
    return " ".join(w.capitalize() for w in s.split(" "))

def is_anagram(a: str, b: str) -> bool:
    return Counter(a) == Counter(b)

def first_non_repeating_char(s: str) -> str | None:
    counts = Counter(s)
    for ch in s:
        if counts[ch] == 1:
            return ch 
    return None

def char_freq(s: str) -> dict[str, int]:
    frequent: dict[str, int] = {}
    for ch in s:
        frequent[ch] = frequent.get(ch, 0) + 1 
    return frequent 

def most_freq_char(s: str) -> str | None:
    if not s:
        return None 
    frequent = Counter(s)
    return max(frequent, key=frequent.get)



def dedup_chars(s: str) -> str:
    seen: set[str] = set()
    out: list[str] = []
    for ch in s:
        if ch not in seen:
            seen.add(ch)
            out.append(ch)
    return "".join(out)

def all_nums(s: str) -> bool:
    return s.isdigit()

def sum(nums: list[int]) -> int:
    total = 0 
    for num in nums:
        total += num 
    return total

def max_list(nums: list[int]) -> int:
    best = nums[0]
    for x in nums:
        if x > best:
            best = x 
    return best 

def second_largest(nums: list[int]) -> int | None:
    first = second = None
    for x in nums:
        if first is None or x > first:
            second = first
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

def dedup_chars(nums: list[int]) -> list[int]:
    seen: set[int] = set()
    out: list[int] = []
    for x in nums:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out 

def count_elements(nums: list[int]) -> dict[int, int]:
    return dict(Counter(nums))

    