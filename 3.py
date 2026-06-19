"""
두 줄이 입력됩니다.

첫 줄: 공백으로 구분된 정수들 (같은 값이 여러 번 나올 수 있음)

둘째 줄: 삭제할 정수 하나 (집합에 없을 수도 있음)

첫 줄의 정수들로 (중복 제거된) 집합을 만든 뒤, 둘째 줄의 값을 삭제하고,
남은 값을 오름차순(숫자 기준)으로 공백 구분하여 한 줄에 출력하시오.
(문자열이 아니라 정수로 다뤄야 2, 10 의 순서가 올바릅니다.)

[개념]
set 은 중복을 자동 제거한다.
s.discard(x) 는 x 가 없어도 에러가 나지 않는다. (s.remove(x) 는 없으면 KeyError)
→ 삭제 대상이 있을지 확신할 수 없으면 discard 가 안전하다.
출력 정렬: sorted(s), 문자열로 합치기: " ".join(str(x) for x in ...).

예시:
입력: 10 20 20 30 / 20 → 출력: 10 30
입력: 5 5 5 / 99 → 출력: 5 (99 는 없지만 에러 없이 통과)
입력: 1 2 3 / 2 → 출력: 1 3
입력: 2 10 3 / 99 → 출력: 2 3 10 (정수 기준 정렬 → 10 이 3 뒤에 온다)
"""

# discard(x) 는 x 가 없어도 안전합니다 (remove 와의 차이).
nums = input().split()      # 정수 문자열들 (중복 가능) — int 로 변환 필요
target = input()            # 삭제할 정수 — int 로 변환 필요

# nums와 target을 정수로 변환
target = int(target)
set_nums = set(map(int, nums))   # set으로 중복값 제거

# nums 안의 target 정수 삭제
set_nums.discard(target)

# 남은 값을 오름차순으로 정렬 후 출력
print(" ".join(map(str, sorted(set_nums))))