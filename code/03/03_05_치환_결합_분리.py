# 실습 1
text = "설비 정상 가동"
print(text.replace("정상", "점검"))


# 실습 2
text_2 = "PUMP A 03"
print(text_2.split())


# 실습 3
list = "a,b,c,d"
print(list.split(","))


# 실습 4
split = "a,b,c,d"
print(split.split(",", 1))


# 실습 5 ( #? 하나의 변수에 한개의 문자열(str)만 존재하는 경우)
date = "2025, 01, 15"  # ? 한개의 문자열 class : str
lsited_date = date.split(
    ", "
)  # ? 한개의 문자열을 구분자(, )로 구분하여 3개의 문자열로 쪼개기 : list
joined_date = "-".join(
    lsited_date
)  # ? 하나의 변수에 3개의 문자열로 쪼개놓은 상태에서 원하는 구분자(-)로 한개의 문자열로 합치기 : str
print(joined_date)

replace_date = date.replace(
    ", ", "-"
)  # * 한개의 문자열을 쪼개지 않고 replace로 바로 고쳐쓰는 방식 : str -> str
print("replace :", replace_date)

# date_list = [
#     "2025",
#     "01",
#     "15",
# ]  #! 한개의 변수에 []를 이용하여 3개의 문자열을 저장하는 방식 class : list
# joined_date_list = "-".join(date_list) # 앞의 구분자("-")로 ()내의 변수에 입력된 문자열들을 하나의 문자열로 합친다(join). class : str
# print(joined_date_list)


# 실습 6
print("2025", "01", "15", sep="-")
print("2025", "01", "15", sep=",")


# 실습 7
date_7 = "2025/01/15"  # str
listed_date_7 = date_7.split("/")  # list
joined_date_7 = "-".join(listed_date_7)  # str
# ? "-".join(date_7.split("/"))으로 하나의 문장으로 나타낼 수 있음
print(joined_date_7)


# 실습 8
text_8 = "1, NORMAL ,25.3"
list_text_8 = text_8.split(",")[
    1
]  #! 한개의 문자열(str)을 3개의 문자열(list)로 나누고 그 중에서 NORMAL 에 해당하는 1번 인덱스 만을 선언
list_text_8_2 = list_text_8.strip().lower()
print(list_text_8_2)
