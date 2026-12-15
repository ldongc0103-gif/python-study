rents = [55, 60, 48, 70, 52] # 원룸 월세 (만원)

print(rents[0])              # 첫 번째 값 (번호는 0부터)
print(rents[-1])             # 마지막 값
print(rents[1:3])           # 1번부터 2번까지 (3번은 포함되지 않음)

rents.append(65)                 # 맨 뒤에 추가
print(len(rents))                # 리스트 길이
print(sum(rents))                # 리스트 합계
print(max(rents), min(rents))   # 리스트 최대값과 최소값

rents.append(80)
print(round(sum(rents) / len(rents), 1))

sorted_rents = sorted(rents, reverse=True)
print(sorted_rents[0:3])