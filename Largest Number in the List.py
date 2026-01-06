nums = input().split()

length = len(nums)
biggest_number = -2
for num in range(length):
    smallest_number = int(nums[num])
    if smallest_number > biggest_number:
        biggest_number = smallest_number
    else:
        biggest_number
print(biggest_number)