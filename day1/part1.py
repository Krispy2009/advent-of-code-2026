counts = {}
with open('input.txt', 'r') as file:
    for line in file:
        for item in line.strip().split():
            counts[item] = counts.get(item, 0) + 1

print(counts)

sorted_counts = sorted(counts.items(), key=lambda x: x[1], reverse=True)
top3 = sorted_counts[:3]
print("Top 3 most frequent items:")
print(top3)
total = 1
for item in top3:
    total *= int(item[0])
print("Product of the IDs of the top 3 items:", total)