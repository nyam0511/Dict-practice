"""
두 줄이 입력됩니다.

첫 줄: 집합 A 의 원소 (공백 구분 정수)
둘째 줄: 집합 B 의 원소 (공백 구분 정수)
다음 네 줄을 차례대로 출력하시오. 각 줄은 결과를 오름차순 공백 구분 으로 출력합니다.
(어떤 연산 결과가 빈 집합이면 그 줄은 빈 줄로 둡니다.)

합집합 A | B
교집합 A & B
차집합 A - B (A 에만 있는 것)
대칭차 A ^ B (한쪽에만 있는 것)

[개념]
| 합집합, & 교집합, - 차집합, ^ 대칭차.
A - B 와 B - A 는 결과가 다르다 (방향 주의).
set 은 순서가 없으므로 출력 전 sorted(...) 로 정렬한다.

예시:
입력: 1 2 3 4 / 3 4 5 6 → 출력:
1 2 3 4 5 6
3 4
1 2
1 2 5 6
"""

# 각 연산 결과를 sorted 로 정렬해 한 줄씩 출력하세요.
A = set(int(x) for x in input().split())
B = set(int(x) for x in input().split())

# 합집합(A | B), 교집합(A & B), 차집합(A - B), 대칭차(A ^ B)를 각각 오름차순 공백 구분으로 출력
print(" ".join(map(str, sorted(A | B))))
print(" ".join(map(str, sorted(A & B))))
print(" ".join(map(str, sorted(A - B))))
print(" ".join(map(str, sorted(A ^ B))))