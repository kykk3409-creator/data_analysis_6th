# 실습 1

name = input("이름을 입력하세요 : ")
print("안녕하세요", name, "님!")  # 안녕하세요 김재훈 님!


# 실습 2
print("===========")

present_year = 2026
birth_year = int(input("태어난 연도를 입력하세요 : "))
age = present_year - birth_year + 1  # 한국 나이

print("현재 나이는", age, "세 입니다.")  # 현재 나이는 27 세 입니다.


# 실습 3
print("===========")
country = input("국가명을 입력하세요 : ")
city = input("도시명을 입력하세요 : ")
print(country, "의", city, "에 거주하시는군요!")  # 한국의 포항에 거주하시는군요!


# 실습 4
print("===========")
x = int(input("정수 x를 입력하세요 : "))
y = int(input("정수 y를 입력하세요 : "))
print("x + y =", x + y)
print("x - y =", x - y)
print("x * y =", x * y)
print("x / y =", x / y)
print("x ** y =", x**y)
print("x // y =", x // y)
print("x % y =", x % y)


# 실습 5
print("===========")
temp = float(input("온도를 입력하세요 :"))

setting_temp = 77
print("온도 비교 :", temp > setting_temp)


# 실습 6
print("===========")
score_A = float(input("A과목의 점수를 입력하세요 : "))
score_B = float(input("B과목의 점수를 입력하세요 : "))
score_C = float(input("C과목의 점수를 입력하세요 : "))

score_avg = (score_A + score_B + score_C) / 3  # float

score_is_ok = score_avg >= 60

print("평균 점수는 60점 이상입니다 : ", score_is_ok)
print("당신의 평균 점수는 ", score_avg, "입니다")
