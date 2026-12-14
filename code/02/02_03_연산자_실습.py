# 실습 1
a = 17
b = 5

print(a + b)  # 22
print(a - b)  # 12
print(a * b)  # 85
print(a / b)  # 3.4
print(a // b)  # 3
print(a % b)  # 2
print(a**b)  # 1419857


# 실습 2
print("===========")
score_1 = 87
score_2 = 92
score_3 = 88

score_avg = (score_1 + score_2 + score_3) / 3
print("평균 점수 :", score_avg)  # 89.0

length = 5
width = 3
height = 10

# area = length * width
# volume = length * width * height
print("넓이 :", length * width)  # 15
print("부피 :", length * width * height)  # 150

square_width = 4
print("정사각형 넓이 :", square_width**2)  # 16

# 실습 3
print("===========")
print(3 == 3)  # True
print(3 != 5)  # True
print(3 > 5)  # False
print(3 < 5)  # True
print(3 >= 3)  # True
print(3 <= 2)  # False


# 실습 4
temp = 85
print("온도 범위 판정 :", 60 <= temp <= 90)  # True

pre = 5
print("압력 범위 판정 :", 3 <= pre <= 7)  # True

print("온도 & 압력 범위 판정 :", (60 <= temp <= 90) and (3 <= pre <= 7))  # True

# 실습 5
inventory = 100
print("현 재고량 :", inventory)  # 현 재고량 : 100
inventory += 50
print("입고 물량 50에 따른 현 재고량 :", inventory)  # 입고 물량 50 : 150
inventory -= 30
print("출고 물량 30에 따른 현 재고량 :", inventory)  # 출고 물량 30 : 120
inventory += 5
print("반품 물량 5에 따른 현 재고량 :", inventory)  # 반품 물량 5 : 125

# 실습 6
total_prod = 500
error = 23
print("불량률(%) :", (error / total_prod) * 100, "%")  # 불량률(%) : 4.6

time_prod = 21
print("가동률(%) :", time_prod / 24 * 100, "%")  # 가동률(%) 87.5

# 실습 7
hour = 500 // 60
min = 500 % 60
print("500분 =", hour, "시간", min, "분")  # 500분은 8 시간 20 분

