# 1. 자료형 확인
a = 10
b = 10.5
c = "Hello"
d = True
print(type(a))
print(type(b))
print(type(c))
print(type(d))

# 2. 형변환
string = "123"
float_num = 3.7
integer_num = 100

print(int(string))
print(int(float_num))
print(str(integer_num))

# 3. 문자열 인덱싱.슬라이싱 / 함수
scores = [72, 85, 60, 93, 78]
print(scores[0])
print(scores[1:3])

sentence = "Python is a powerful programming language."
Uppercase_sentence = sentence.upper()
print(Uppercase_sentence)
Lowercase_sentence = sentence.lower()
print(Lowercase_sentence)
Split_sentence = sentence.split()
print(Split_sentence)
Joined_sentence = " ".join(Split_sentence)
print(Joined_sentence)
print(f"Length of the sentence: {len(sentence)}")

# 4. 리스트 응용
sorted_scores = sorted(scores, reverse=True)
print(sorted_scores[:2])
# 4-2. for 문 사용하면
k = []
for score in sorted_scores:
    if score >= 80:
        k.append(score)
print(k)

# 중첩 리스트
nested_list = [[1,2],[3,4]]
print(nested_list[1][1])