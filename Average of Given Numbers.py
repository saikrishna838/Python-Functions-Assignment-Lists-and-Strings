nums = input().split()

length = len(nums)
addition = 0

for num in range(length):
    addition = addition + int(nums[num])
division = round(addition / length, 2)
print(division)