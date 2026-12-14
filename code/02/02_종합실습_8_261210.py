# ? 1. 교통카드 잔액 갱신하기
# * 현재 잔액은 3,000원입니다.카드 번호와 충전할 금액을 input()으로 각각 입력받으세요.
# * 1. 잔액 변수에 충전 금액을 더하고, 카드 번호와 충전 직후 잔액을 출력하세요.
# * 2. 같은 잔액 변수에서 버스 요금 1,500원을 빼고, 결제 후 잔액을 출력하세요.

###출력 결과(예시)###
# 카드 번호: 0084
# 충전 후 잔액: 8000
# 사용 후 잔액: 6500

money = 3000
number_card = input("카드 번호를 입력해주세요 :")
money += int(input("충전할 금액을 입력해주새요 :"))
print("카드 번호 :", number_card)
print("충전 후 잔액 :", money)
charge = 1500
money -= charge
print("사용 후 잔액 :", money)


# ? 2. 두 영상의 재생 시간 합치기
# * 두 영상의 길이를 각각 초 단위의 정수로 입력받으세요.
# * 두 길이를 더한 뒤, 전체 재생 시간이 몇 분 몇 초인지 출력하세요.

##출력 결과(예시)###
# 영상 전체 길이: 2분 55초

print("===================")
play_time_1 = int(input("첫 번째 영상의 시간을 초 단위로 입력하세요 :"))
play_time_2 = int(input("두 번째 영상의 시간을 초 단위로 입력하세요 :"))

total_play_time = play_time_1 + play_time_2
total_play_time_min = total_play_time // 60
total_play_time_sec = total_play_time % 60
print("영상 전체 길이 :", total_play_time_min, "분", total_play_time_sec, "초")


# ? 3. 평균 점수와 수료 여부 구하기
# * 필기 점수와 실습 점수를 각각 입력받으세요.
# * 두 점수에는 소수점이 있을 수 있습니다.
# * 1. 두 점수의 평균을 구해 출력하세요.
# * 2. 평균이 80점 이상이고 실습 점수가 70점 이상이면 수료입니다.
# * 3. 수료 여부를 True 또는 False로 출력하세요.

###출력 결과(예시)###
# 필기 점수: 97.5
# 실습 점수: 62.5
# 점수 평균: 80
# 수료 여부: False

score_writting = float(input("필기 시험 점수를 입력하세요 :"))
score_playing = float(input("실습 시험 점수를 입력하세요 :"))
print("필기 점수 :", score_writting)
print("실습 점수 :", score_playing)

socre_avg = (score_writting + score_playing) / 2
print("점수 평균 :", int(socre_avg))

score_avg_target = 80
socre_playing_target = 70

is_pass_class = socre_avg >= score_avg_target and score_playing >= socre_playing_target
print("수료 여부 :", is_pass_class)
