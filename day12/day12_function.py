scores = [72, 85, 60, 93, 78]
# 1. 이름을 받아 "안녕하세요, 민수님!"을 돌려주는 함수 greet(name)
def greet(name):
    return f"안녕하세요, {name}님!"
print(greet('민수'))

def introduce(name, age):
    return f"{name}님은 {age}살입니다"
print(introduce('민수', 25))

# 2. 점수를 받아 학점을 돌려주는 함수
scores = {"민수": 72, "지은": 85, "현우": 60, "서연": 93}
def get_grade(score):
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    else:
        return 'F'
print(get_grade(93))
print(get_grade(80))
print(get_grade(60))

# 3. 리스트를 받아 평균을 돌려주는 함수
scores = [72, 85, 60, 93, 78]
def get_averages(numbers):
    return sum(scores) / len(scores)
print(get_averages(scores))

# 4. 리스트를 받아 가장 큰 값을 돌려주는 함수
def get_max(numbers):
    first_grade = 0
    for number in numbers:
        if number > first_grade:
            first_grade = number
    return first_grade
print(get_max(scores))

# 5. scores를 돌면서 get_grade를 불러 "72점: C" 형식으로 출력하기
for score in scores: 
    print(f'{score}점: {get_grade(score)}')

# 6. 리스트를 받아 값별 개수를 딕셔너리로 돌려주는 함수
def count_items(items):
     diction = {}
     for item in items:
         if item in diction:
             diction[item] += 1
         else:
             diction[item] = 1
     return diction
print(count_items(["사과", '배', "사과"]))