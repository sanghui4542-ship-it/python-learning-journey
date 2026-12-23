# 2026.12.24 | 먼저 실행하고 TODO를 하나씩 완성하세요.
current_year = 2026
birth_year_text = "2000"

print("올해", current_year, type(current_year))
print("변환 전", birth_year_text, type(birth_year_text))

# TODO 1. int()로 birth_year_text를 정수로 바꿔 birth_year에 저장하세요.
# 아래 두 줄에서 맨 앞의 #을 지우고 ...을 식으로 바꾸세요.
birth_year = int(birth_year_text)
print("변환 후", birth_year, type(birth_year))

# TODO 2. 두 연도 변수로 차이를 계산하세요. 아래 두 줄도 같은 방식으로 고치세요.
year_gap = current_year - birth_year
year_gap2 = current_year - int(birth_year_text)
print("연도 차이", year_gap, "년")
print("연도 차이", year_gap2, "년")

# TODO 3. 맨 위의 "2000"만 "1998", "2026"으로 바꿔 각각 실행하세요.

