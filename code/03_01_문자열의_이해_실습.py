# 실습 1
notice = """가동 점검표
1. 온도 확인
2. 압력 확인"""
print(notice)


# 실습 2
code = "PUMP_A"
condition = "정상"
date = "2025-01-15"

print(code + "/" + condition + "/" + date)


# 실습 3
code_3 = "PUMP_A"
condition_3 = "정상"
int_3 = "1200 시간"
date_3 = "2025-01-15"

message = (
    "설비 :"
    + code_3
    + "\n"
    + "상태 :"
    + condition_3
    + "\n"
    + "가동 :"
    + int_3
    + "\n"
    + "날짜 :"
    + date_3
)
#! \는 키보드 상의 원화 마크
# message를 작성할 때 내용 전체를 문자열로 "" 작성하지 않고 문자열을 포함하는 변수로 사용하였기 때문에 \n은 문자열로서 "\n"으로 표현해서 하나의 문자열로 만들어야 한다
print(message)
