district = "홍대" # 문자열 str
monthly_rent = 55 # 정수 int (만원)
area = 19.8 # 실수 float (m^2)
has_parking = False # 참/거짓 bool

print(type(district))
print(type(monthly_rent))
print(type(area))
print(type(has_parking))

yearly_rent = monthly_rent * 12
print(f"{district} 원룸의 1년 월세: {yearly_rent}만원")

print("50" + "10")
print(int("50") + int("10"))


price_per_area = round((monthly_rent / area) ,2)
print(price_per_area)