logs = [
    ("민수", "로그인"), ("지은", "로그인"), ("민수", "구매"),
    ("서연", "로그인"), ("민수", "로그인"), ("지은", "구매"),
    ("민수", "구매"),
]

# 1. "로그인" 기록이 모두 몇 번인지 세기
login_counts = 0
for name, item in logs:
    if item == "로그인":
        login_counts = login_counts + 1
print(login_counts)

# 2. 기록에 나온 사람이 몇 명인지 구하기 (중복 제외)
users = set()
for name, item in logs:
    users.add(name)
print(len(users))

#3. 사람별 기록 횟수를 딕셔너리로 구하기
counts = {}
for name, item in logs:
    if name in counts:
        counts[name] += 1
    else:
        counts[name] = 1
print(counts)

#4. 기록이 가장 많은 사람과 횟수 찾기
best_name = ""
best_count = 0
for name, count in counts.items():
    if count > best_count:
        best_count = count
        best_name = name
print(best_name, best_count)

# 5. 로그인은 했지만 구매는 안 한 사람 찾기
people_login = set()
people_buy = set()
for name, item in logs:
    if item == "로그인":
        people_login.add(name)
    elif item == "구매":
        people_buy.add(name)
wants = people_login - people_buy
print(wants)

# 6. 로그인한 사람 중 구매한 사람의 비율(%) 구하기
prop = (len(people_buy) / len(people_login)) * 100
print(round(prop,1))