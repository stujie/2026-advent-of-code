# author: stujie
# advent of code: dusty shed part 1

from collections import Counter

input_file = open(r'1-day\1-part\input.txt', 'r')

# txt -> int, discard empty vals 
ids = [int(i) for i in input_file.read().splitlines() if i.strip()]

# top 3 unique ids & their counts
counts = Counter(ids)
top_3 = [id_num for id_num, count in counts.most_common(3)]

# calculate answer (product of top 3 ids)
common_ids = []
prod = 1
for num in top_3:
    common_ids.append(num)
    prod = prod*num

# print answer
print(f"The 3 most common ID's are {common_ids[0]}, {common_ids[1]}, and {common_ids[2]}.")
print(f"The product of these 3 ID's are {prod}.")


