# author: stujie
# advent of code: dusty shed part 2

from collections import Counter

input_file = open(r'1-day\1-part\input.txt', 'r')

# txt -> int, discard empty vals 
ids = [int(i) for i in input_file.read().splitlines() if i.strip()]

# last 3 unique ids & their counts
counts = Counter(ids)
last_3 = [id_num for id_num, count in counts.most_common()[None:-4:-1]] # there has to be a better way to do this
print(last_3)

# calculate product of last 3 ids
least_common_ids = []
prod = 1
for num in last_3:
    least_common_ids.append(num)
    prod = prod*num

print(f"The 3 least common ID's are {least_common_ids[0]}, {least_common_ids[1]}, and {least_common_ids[2]}.")
print(f"The product of these 3 ID's are {prod}.")
