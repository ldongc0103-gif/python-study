sales = [
    ("서울", "커피", 4500), ("부산", "케이크", 6500),
    ("서울", "케이크", 6500), ("대구", "커피", 4500),
    ("부산", "커피", 4500), ("서울", "커피", 4500),
]

sales_price = 0
for region, item, price in sales:
    sales_price = sales_price + price

print(sales_price)

sales_menu = 0
for _, menu, _, in sales:
    if menu == "커피":
        sales_menu = sales_menu + 1

print(sales_menu)

sales_count = {}
for region, item, price in sales:
    if region in sales_count:
        sales_count[region] += price
    else:
        sales_count[region] = price

print("sales_count", sales_count)

best_region = ""
best_price = 0
for region, price in sales_count.items():
    if price > best_price:
        best_price = price
        best_region = region

print(best_region)

worst_region = ""
worst_price = float("inf")
for region, price in sales_count.items():
    if price < worst_price:
        worst_price = price
        worst_region = region

print(worst_region)


for region, price in sales_count.items():
    if price >= 10000:
        print(f"{region} : 우수")
    else:
        print(f"{region} : 보통")