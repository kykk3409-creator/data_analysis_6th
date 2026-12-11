# 실습 1
print("====실습1=====")
ready = "ready"
uppered_ready = ready.upper()

print(uppered_ready)


# 실습 2
print("====실습2=====")
warning = "WARNING"
lowered_warning = warning.lower()

print(lowered_warning)


# 실습 3
print("====실습3=====")
name = "kim chul soo"
print(name.title())


# 실습 4
print("====실습4=====")
fault_1 = "Fault"
fault_2 = "FAULT"
print("원본 :", fault_1 == fault_2)

print("lower :", fault_1.lower() == fault_2.lower())


# 실습 5
print("====실습5=====")
ABC = "ABC"
Abc = "Abc"
abc = "abc"
print("ABC is upper :", ABC.isupper(), "\n ABC is lower :", ABC.islower())
print("Abc is upper :", Abc.isupper(), "\n Abc is lower :", Abc.islower())
print("abc is upper :", abc.isupper(), "\n abc is lower :", abc.islower())


# 실습 6
print("====실습6=====")
file = "Sensor_LOG.CSV"
file_lowered = file.lower()

print("시작 sensor :", file_lowered.startswith("sensor"))
print("끝 .csv :", file_lowered.endswith(".csv"))


# 실습 7
print("====실습7=====")
status = "   가동중   "
print("[", status.strip(), "]", "(앞 뒤 공백 사라짐)")


# 실습 8
print("====실습8=====")
text = "   대기   "
print("lstrip :", "[", text.lstrip(), "]")
print("rstrip :", "[", text.rstrip(), "]")

# 실습 9
print("====실습9=====")
text_9 = "***경고***"
print(text_9.strip("*"))


# 실습 10
print("====실습10=====")
text_10 = "   WARNING   "
print(text_10.strip().lower())


# 실습 11
print("====실습11=====")
text_11 = "   경보   "
print(text_11)
text_11 = text_11.strip()
print(text_11)
