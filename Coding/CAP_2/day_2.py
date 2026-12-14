def reverse_string(s: str) -> str:
    chars = list(s)
    left, right = 0, len(chars) - 1 

    while left < right:
        chars[left], chars[right] = chars[right], chars[left]
        left += 1 
        right -= 1 

    return "".join(chars)


def is_palindrome(s: str) > bool:
    cleaned = "".join(ch.lower() for ch in s if not ch.isspace())
    left, right = 0, len(cleaned) - 1 

    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1 
        right -= 1 

    return True


def word_frequency(sent: str) -> dict[str, int]:
    counts: dict[str, int] = {}

    for word in sent.lower().split():
        counts[word] = counts.get(word, 0) + 1 
    
    return counts


def two_sum(nums: list[int], target: int) -> list[int]:
    seen: dict[int, int] = {}

    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i 
    
    return []




# Time Complexity: O(n) | Space Complexity: O(1)
def find_largest(nums: list[int | float]) -> int | float:
    if not nums:
        raise ValueError("nums must not be empty")

    largest = nums[0]

    for num in nums[1:]:
        if num > largest:
            largest = num

    return largest


# Time Complexity: O(n) | Space Complexity: O(n)
def remove_duplicates(nums: list[int]) -> list[int]:
    seen: set[int] = set()
    result: list[int] = []

    for num in nums:
        if num not in seen:
            seen.add(num)
            result.append(num)

    return result


# Time Complexity: O(n) | Space Complexity: O(n)
def remove_duplicates(nums: list[int]) -> list[int]:
    seen: set[int] = set()
    result: list[int] = []

    for num in nums:
        if num not in seen:
            seen.add(num)
            result.append(num)

    return result


