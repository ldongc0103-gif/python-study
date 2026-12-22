scores = {"민수": 72, "지은": 85, "현우": 60, "서연": 93}

print(scores["지은"])

scores["도윤"] = 78
scores["현우"] = 65

print(scores.get("하늘")) 

for name, score in scores.items():
    print(f"{name} : {score}")

cut_off = 80
for name, score in scores.items():
    if score >= cut_off:
        print([f"{name}"])

word = "banana"
counts = {}
for ch in word:
    if ch in counts:
        counts[ch] += 1
    else:
        counts[ch] = 1

print(counts)