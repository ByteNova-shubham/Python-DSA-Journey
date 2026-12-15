nums = [10, 25, 5, 40, 15]

largest = nums[0]

for i in range(len(nums)):
    if nums[i] > largest:
        largest = nums[i]

print("Largest element:", largest)
