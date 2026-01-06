num_list = input().split()

product = 1

length = len(num_list)
for num in range(length):
    product = product * int(num_list[num])
print(product)