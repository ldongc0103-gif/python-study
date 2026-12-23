point = (3, 5)
x = point[0]
y = point[1]
print("x:", x)
print("y:", y) 

# point[0] = 10  # This will raise an error because tuples are immutable  

visits = ["민수", "지은", "민수", "서연", "지은", "민수"]
unique_visits = set(visits)
print("Unique visits:", unique_visits)

mon = {"민수", "지은", "서연"}
tue = {"지은", "도윤", "서연"}
print("both days:", mon & tue)
print("either day:", mon | tue)
print("only monday:", mon - tue)

orders = [("사과", 3), ("배", 2), ("사과", 5), ("귤", 4),("배", 1)]
order_counts = {}
for item, count in orders:
    if item in order_counts:
        order_counts[item] += count
    else:
        order_counts[item] = count

print("Order counts:", order_counts)

best_item = ""
best_count = 0

for item, count in order_counts.items():
    if count > best_count:
        best_count = count
        best_item = item

print(best_item, best_count)

worst_item =""
worst_count = float("inf")

for item, count in order_counts.items():
    if count < worst_count:
        worst_count = count
        worst_item = item

print(worst_item, worst_count)