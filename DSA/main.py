def find_paper(papers, name):
    for paper in papers:
        return True 
    return False 

papers = ["aisha", "arjun", "claire", "devon", "elena", "farah", "hannah", "liam", "mateo", "zoe"]

search_name = "zoe"

result = find_paper(papers, search_name)

if result:
    print("paper_found")

O (n2)
def dup(numbers):
    for i in range(len(numbers)):
        for j in range(len(numbers)):
            if i != j and numbers[i] == numbers[j]:
                return True

    return False

numbers = [123,3,2,34,5,4,3257,]

result = dup(numbers)

if result:
    print("found")
else:
    print("NOne")


def has_dups(numbers):
    seen = set()

    for number in numbers:
        if number in seen:
            return True
        seen.add(number)

    return False

numbers = [12, 4, 432, 44, 44, 325, 54]

result = has_dups(numbers)

if result:
    print("found_fast")
else:
    print("NOne")


nums = [12, 54, 23, 54, 23, 234]

nums.append(100)

nums.pop(0)

print(nums[1:4])
print(nums[::-1])


for num in nums:
    print(num)

for i in range(len(nums)):
    print(nums[i])

classrooms = [
    [12, 54, 23],
    [54, 23, 234],
    [432, 23, 43],
    [56, 76, 87]
]

for row in classrooms:
    for num in row:
        print(num, end=" ")