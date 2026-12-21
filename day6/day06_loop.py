k = 0
for i in range(1, 101):
    k = k + i
print(k)    

a =[]
for j in range(1, 31):
    if j % 3 == 0:
        a.append(j)
print(a)

b = 0
c = 0
while c < 100:
    b = b + 1
    c = b + c
print(b)
print(c)

for m in range(2, 10):
    for n in range(2, 10):
        print(m * n, end="\t")
    print()


scores = [72, 85, 60, 93, 78]
grade = ""
for score in scores:
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    else:
        grade = "F"
    print(f"Score: {score}, Grade: {grade}")
