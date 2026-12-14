# # 실습 1
# count = 3  # (정수)
# temp = 25.5  # (실수)
# name = "sensor_A"  # (문자열)
# is_ok = True  # (불리언)

# print("정수형 변수 :", count)  # 정수형 변수 : 3
# print("실수형 변수 :", temp)  # 실수형 변수 : 25.5
# print("문자열 변수 :", name)  # 문자열 변수 : sensor_A
# print("불리언 변수 :", is_ok)  # 불리언 변수 : True

# # 실습 2
# print("정수형 변수 :", type(count))  # 정수형 변수 : <class 'int'>
# print("실수형 변수 :", type(temp))  # 실수형 변수 : <class 'float'>
# print("문자열 변수 :", type(name))  # 문자열 변수 : <class 'str'>
# print("불리언 변수 :", type(is_ok))  # 불리언 변수 : <class 'bool'>

# # 실습 3
# print(type(100)) # <class 'int'>
# print(type(100.0)) # <class 'float'>
# print(type("100")) # <class 'str'>


# # 실습 4
# print(1 + 3.5) # 4.5
# print("3" + "7") # 37
# #print(30 + "번 째 점검") # int + str 오류 발생(typeError)

# # 실습 5
# print(3 > 2) # True
# print(5 == 5) # True
# print(type(3 > 2)) # <class 'bool'>

# # 실습 6
# x = 10
# print(type(x)) # <class 'int'>

# x = 10.0
# print(type(x)) # <class 'float'>

# x = "10"
# print(type(x)) # <class 'str'>

# 실습 7
device_temp = 25.5  # (실수)
check_count = 3  # (정수)
device_name = "sensor_A"  # (문자열)
is_normal = True  # (불리언)

print(
    type(device_temp), type(check_count), type(device_name), type(is_normal)
)  # 25.5 3 sensor_A True
