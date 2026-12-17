scores = [72, 85, 60, 93, 78]
print(scores[0])
print(scores[-1])
print(scores[:3])
scores.append(88)
scores.remove(60)
print(sum(scores) / len(scores))
print(max(scores))
print(sorted(scores))