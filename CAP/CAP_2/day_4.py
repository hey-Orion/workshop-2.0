for n in nums:
    total += 1 
print(total)

for n in nums[1:]:
    if n > largest:
        largest = n 
print(largest)

count = 0
for ch in text:
    if ch in vowels:
        count += 1 
print(count)

evens = []
for n in nums:
    if n % 2 == 0:
        evens.append(n)
print(evens)

for ch in text:
    rev_text = ch + rev_text
print(rev_text)

out = [] #idk
for i in range(1, 16):
    if i % 3 == 0 and i % 5 == 0:
        out.append("FizzBuzz")
    elif i % 3 == 0:
        out.append("Fizz")
    elif i % 5 == 0:
        out.append("Buzz")
    else:
        out.append(str(i))
print(", ".join(out))

count = 0
for ch in word:
    if ch == target:
        count += 1 
print(count)

nums = []
unique_sort = sorted(set(nums))
print(unique_sort)

nums = []
count = 0
for n in nums:
    if n > 10:
        count += 1 
print(count)

for word in sentence.split():
    if len(word) > max_len:
        max_len = len(word)
print(max_len)

names = [] #idk
upper_n = [name.upper() for name in names]
print(upper_n)

scores = {"a": 3, "b": 7, "c": 5}
best_key = None
best_val = None
for k, v in scores.items():
    if best_val is None or v > best_val:
        best_val = v
        best_key = k
print(best_key)  # "b"