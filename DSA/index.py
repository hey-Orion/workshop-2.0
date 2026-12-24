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

