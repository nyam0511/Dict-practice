"""
공백으로 구분된 단어들이 한 줄로 입력됩니다.
중복을 제거한 고유 단어의 개수를 한 줄로 출력하시오.

[입력]
한 줄: 공백으로 구분된 단어들 (같은 단어가 여러 번 나올 수 있음)

[출력]
한 줄: 고유 단어의 개수 (정수)

[개념]
중복 제거는 set(리스트) 한 번이면 끝난다.
빈 집합이 필요할 땐 set() 으로 만든다. {} 는 빈 set 이 아니라 빈 dict 임에 주의.
개수는 len(...).

예시:
입력: apple banana apple cherry banana → 출력: 3 (apple, banana, cherry)
입력: solo → 출력: 1
입력: a a a a → 출력: 1
"""

# 빈 set 은 set() 으로 만든다 ({} 는 빈 dict).
words = input().split()

# words의 중복 단어를 set()으로 제거
print(len(set(words)))