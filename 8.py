"""
두 줄이 입력됩니다.

첫 줄: 허용 목록 단어들 (공백 구분)
둘째 줄: 검사할 단어들 (공백 구분)

둘째 줄의 단어를 순서대로 검사하여, 허용 목록에 있으면 O, 없으면 X 를
공백 없이 이어붙여 한 줄로 출력하시오.

[개념]
x in some_set 으로 포함 여부를 검사한다.
멤버십 검사는 list 보다 set 이 훨씬 빠르다 (hash 기반, 평균 O(1)).
허용목록·차단목록·중복확인처럼 "있나?" 를 자주 묻는 경우 set 이 유리하다.

예시:
입력: apple banana / apple cherry banana → 출력: OXO
입력: 1 2 3 / 2 5 → 출력: OX
입력: a / b c d → 출력: XXX
"""

# 허용 목록은 set 으로 만들면 in 검사가 빠릅니다.
allow = set(input().split())
queries = input().split()

# allow 안에 queries가 있으면 O 출력, 없으면 X 출력
print("".join("O" if query in allow else "X" for query in queries))