# 실습 1
name = "PUMP_A"
temp = 87
print(f"설비 {name}, 온도{temp}도")


# 실습 2
score_1 = 88
score_2 = 31
score_3 = 73

print(f"평균 점수는 {(score_1+score_2+score_3)/3} 입니다")


# 실습 3
value = 87.456
print(f"소수점 첫째 자리 : {value:.1f}")  # f-string에서 소수점 표시 제한은 항상 ":.1f"
print(f"소수점 둘째 자리 : {value:.2f}")


# 실습 4
text = " 5 , sensor_2 , WARNING , 0.78912 "  # str
listed_text = text.strip().split(",")  # list = 4개의 str
print(
    f"[센서 {listed_text[1]}] 상태 {listed_text[2].lower()}, 측정값 {float(listed_text[3]):.2f}"
)  # ? list를 만들어도 각 내용은 str인 상태이므로 f-string에서 소수점 표시를 위해 문자열(str)을 소수(float)으로 변환할 필요가 있음!
