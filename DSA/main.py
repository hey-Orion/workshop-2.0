# 2 pointer technique

def find_2_numbers(nums, target):
    left = 0
    right = len(nums) - 1 

    while left < right:
        total = nums[left] + nums[right]

        if total == target:
            return [nums[left], nums[right]]

        elif total > target:
            right = right -1 

        else:
            left = left - 1 
    return []

nums = [1, 3, 4, 6, 7, 8, 11, 13, 15, 17, 19, 20, 25, 35]
nums.sort()
print(nums)


print(find_2_numbers(nums, 21))


def clean(names):
    left = 0 
    for right in range()