i needed code for ever dsa question becouse its my first time doing dsa 

def reverse_Str(s: str) -> str:
    chars = list(s)
    left, right = 0, len(chars) - 1 

    while left < right:
        chars[left], chars[right] = chars[right], chars[left]
        left += 1
        right -= 1 

    return "".join(chars)

# Example
print(reverse_Str("hello"))  # "olleh"


def is_palindrome(s: str) -> bool:
    cleaned = "".join(ch.lower() for ch in s if not ch.isspace())
    left, right = 0, len(cleaned) - 1 

    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1

    return True

# Example
print(is_palindrome("A man a plan a canal Panama"))  # True
print(is_palindrome("hello"))                       # False


def word_freq(sent: str) -> dict[str, int]:
    counts: dict[str, int] = {}

    for word in sent.lower().split():
        counts[word] = counts.get(word, 0) + 1
    
    return counts

# Example
print(word_frequency("to be or not to be"))
# {'to': 2, 'be': 2, 'or': 1, 'not': 1}


def two_sum(nums: list[int], target: int) -> list[int]:
    seen: dict[int, int] = {}

    for i, num in enumerate(nums):
        needed = target - num 
        if needed in seen:
            return [seen[needed], i]
        seen[num] = 1
    
    return []

# Example
print(two_sum([2, 7, 11, 15], 9))  # [0, 1]


def are_anagrams(s1: str, s2: str) -> bool:
    if len(s1) != len(s2):
        return False
    
    counts: dict[str, int] = {}

    for ch in s1:
        counts[ch] = counts.get(ch, 0) + 1 

    for ch in s2:
        if ch not in counts or counts[ch] == 0:
            return False
        counts[ch] -= 1 

    return True


# Example
print(are_anagrams("listen", "silent"))  # True
print(are_anagrams("rat", "car"))         # False