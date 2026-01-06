n = int(input())
list = input().split()

length_of_list = len(list)

if length_of_list % 2 == 0:
    last_half_of_list = length_of_list //2
else:
    last_half_of_list = (length_of_list //2) + 1
    
new_last_half_of_list = list[last_half_of_list:]

number_list_of_last_half = [int(num) for num in new_last_half_of_list]
print(number_list_of_last_half)