# 1 masala:

def digit(nums):

    count = {}

    for num in nums:
        if num in count:
            count[num] += 1
        else:
            count[num] = 1

    values = count.values()
    return len(values) == len(set(values))

nums = list(map(int, input("sonlarni kiriting: ").split()))
print(digit(nums))