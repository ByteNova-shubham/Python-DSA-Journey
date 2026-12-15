nums = [12, 5, 30, 2, 18]

smallest = nums[0]

for i in range(len(nums)):
    if nums[i] < smallest:
        smallest = nums[i]

print("Smallest element:", smallest)
