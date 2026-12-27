def stats(*nums):
    total = 0
    max = nums[0]
    min = nums[0]
    count = len(nums)
    for i in range(count):
        total += nums[i]
        if nums[i]>max:
            max = nums[i]
        if nums[i]<min:
            min = nums[i]
    mean = total / count

    return total, count, mean, max, min

total, count, mean, max, min = stats(1,2,3,4)
print(total, count, mean, max, min)