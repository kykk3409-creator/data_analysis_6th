# ? 종합 실습  |  문제 2. 작업자 출입 관리

# * 작업자의 사번과 출입 예정일을 바탕으로 아래와 같은 출입 정보를 출력하세요.

# * [출입 관리 규정]
# * • 사번은 영문자 한 글자와 숫자들로 구성되며, 앞뒤 공백을 제외하고 최소 5자리입니다.
# * • 첫 글자는 소속 팀을 나타냅니다. 팀과 사번의 영문자는 대문자로 표시합니다.
# * • 사번의 첫 글자와 마지막 두 자리만 공개하고 나머지는 한 글자당 * 하나로 가립니다.
# * • 사번 끝 두 자리가 나타내는 수가 홀수이면 홀수일에, 짝수이면 짝수일에 출입할 수 있습니다.
# *   홀수일과 짝수일은 출입 예정일의 '일'을 기준으로 구분합니다.

"""
[출력 예시]
[작업자 출입 정보]
소속 팀: A
사번: A****71
출입 예정일: 2026년 12월 13일
출입 가능 여부: True

[추가 확인]
사번             출입 예정일     표시할 사번    출입 가능 여부
"b0512"          2026-12-13      B**12          False
"  c12345678 "   2026-12-14      C******78      True
"""

# 주어진 데이터
employee_id = "  a038271  "
date = "2026-12-13"


# 아래에 풀이를 작성하고 사번과 날짜를 바꿔서도 확인해 보세요.

team = employee_id.strip()[0].upper()  # A
change_number = len(employee_id.strip())
numbers = employee_id.strip()[1 : change_number - 2]
replace = "*" * change_number
number = (
    team
    + employee_id.strip()[1 : change_number - 2].replace(numbers, replace)
    + employee_id.strip()[5:]  #! 4자리 변환 고민 필요
)
date_list = date.split("-")  # ['2026', '12', '13']
date = date_list[0] + "년" + date_list[1] + "월" + date_list[2] + "일"
is_ok = int(employee_id.strip()[5:]) % 2


print(
    "[작업자 출입 정보] \n소속 팀 :",
    team,
    "\n 사번 :",
    number,
    "\n출입 예정일 :",
    date,
    "\n출입 가능 여부 :",
    is_ok == 1,
)


employee_id = "  b0512  "
date = "2026-12-13"

team = employee_id.strip()[0].upper()  # A
change_number = len(employee_id.strip())
numbers = employee_id.strip()[1 : change_number - 2]
replace = "*" * change_number
number = (
    team
    + employee_id.strip()[1:3].replace(numbers, replace)
    + employee_id.strip()[3:]  #! 4자리 변환 고민 필요
)
date_list = date.split("-")  # ['2026', '12', '13']
date = date_list[0] + "년" + date_list[1] + "월" + date_list[2] + "일"
is_ok = int(employee_id.strip()[3:]) % 2


print(
    "[작업자 출입 정보] \n소속 팀 :",
    team,
    "\n 사번 :",
    number,
    "\n출입 예정일 :",
    date,
    "\n출입 가능 여부 :",
    is_ok == 0,
)


employee_id = "  c12345678  "
date = "2026-12-14"

team = employee_id.strip()[0].upper()  # A
change_number = len(employee_id.strip())
numbers = employee_id.strip()[1 : change_number - 2]
replace = "*" * change_number
number = (
    team
    + employee_id.strip()[1:7].replace(numbers, replace)
    + employee_id.strip()[7:]  #! 4자리 변환 고민 필요
)
date_list = date.split("-")  # ['2026', '12', '13']
date = date_list[0] + "년" + date_list[1] + "월" + date_list[2] + "일"
is_ok = int(employee_id.strip()[7:]) % 2


print(
    "[작업자 출입 정보] \n소속 팀 :",
    team,
    "\n 사번 :",
    number,
    "\n출입 예정일 :",
    date,
    "\n출입 가능 여부 :",
    is_ok == 0,
)
