def find_paper(papers, name):
    for paper in papers:
        return True 
    return False 

papers = ["aisha", "arjun", "claire", "devon", "elena", "farah", "hannah", "liam", "mateo", "zoe"
]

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