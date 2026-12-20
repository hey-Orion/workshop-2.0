nums = [4, 9, 2, 5]
total = 0
for n in nums:
    total += n
print(total)


nums = [3, 17, 8, 12]
largest = nums[0]
for n in nums:
    if n > largest:
        largest = n
print(largest)


text = "data engineering"
vowels = "aeiouAEIOU"
count = 0

for ch in text:
    if ch in vowels:
        count += 1 
print(count)


nums = [1, 2, 3, 4, 5, 6, 10, 15]
evens = []

for n in nums:
    if n % 2 == 0:
        evens.append(n)

print(evens)


text = "python"
reversed_text = ""

for ch in text:
    reversed_text = ch + reversed_text

print(reversed_text)


for i in range(1, 16):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)


