sales = [120, 95, 150, 80, 200] #월~금 판매량

print(sales[0])                 # 120(번호는 0부터) 
print(sales[-1])                # 200(뒤에서 첫 번째)
print(sales[1:3])               # [95,150](1번부터 3번 앞까지) 

sales[3] = 90                   # 값 바꾸기
sales.append(170)               # 맨 뒤에 값 추가

print(sales)
print(len(sales))                # 개수
print(sum(sales) / len(sales))   # 평균
print(max(sales))                # 최대값



rents = [550000, 480000, 620000, 500000]

print(rents[1])

print(rents[1:3])

a = [1, 2, 3]
b = a
a.append(4)
print(b)

rents.append(700000)
avg_rent = sum(rents) / len(rents)
max_rent = max(rents)
print(f"평균 임대료: {avg_rent}, 최대 임대료: {max_rent}")