nums = [4, 7, 2, 9, 5]
total = 0

for num in nums:
    total += num        

print('sum': total)


nums = [14, 3, 29, 8, 21]
largest = nums[0]

for num in nums[1:]:
    if num > largest:
        largest = num 

print('largest', largest)


# Time Complexity: O(n) | Space Complexity: O(1)
text = "Programming in Python"
vowels = set("aeiouAEIOU")
vowel_count = 0

for ch in text:
    if ch is vowels:
        vowel_count += 1 

print(vowel_count)


# Time Complexity: O(n) | Space Complexity: O(n)
nums = [1, 2, 3, 4, 5, 6, 7, 8]
evens = []

for num in nums:
    if num % 2 == 0:
        evens.append(num)
    
print(evens)


# Time Complexity: O(n) | Space Complexity: O(n)
text = "hello"
reversed_text = ""

for ch in text:
    reversed_text = ch + reversed_text

print(reversed_text)


# Time Complexity: O(n) | Space Complexity: O(1)
n = 20

for num in range(1, n + 1):
    if num % 15 == 0:
        print("FizzBuzz")
    elif num % 3 == 0:
        print("Fizz")
    elif num % 5 == 0:
        print("Buzz")
    else:
        print(num)


# Time Complexity: O(n) | Space Complexity: O(1)
word = "banana"
target = "a"
count = 0

for ch in word:
    if ch == target:
        count += 1 

print(f"Occurrences of '{target}' in '{word}':", count)


# Time Complexity: O(n) | Space Complexity: O(1)
word = "racecar"
is_palindrome = True

left = 0 
right = len(word) - 1 

while left < right:
    if word[left] != word[right]:
        is_palindrome = False
        break 
    left += 1 
    right -= 1 

print(f"Is '{word}' a palindrome?:", is_palindrome)