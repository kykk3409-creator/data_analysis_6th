# 실습 1
number = "01012345678"
print(len(number))


# 실습 2
message = "설비 고장 발생"
print("고장" in message, "/", "정상" in message)  # 영문법 생각하며 in 좌우 내용 생각


# 실습 3
text = "sensor_01_temp"
print(text.count("_"))


# 실습 4
texting = "temp_2024"
print(texting.find("_"), "/", texting.find("a"))
print("sss :", texting.find("2"))

# 실습 5
file = "sensor_log.csv"
print(file.startswith("sensor"), "/", file.endswith(".csv"))


# 실습 6
status = "WARNING"
print(status == "WARNING", "/", status == "warning")
