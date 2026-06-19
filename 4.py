"""
공백으로 구분된 단어들이 한 줄로 입력됩니다.
dict 컴프리헨션으로 {단어: 글자수} 매핑을 만든 뒤,
단어를 사전순(오름차순) 으로 단어:길이 형식으로 한 줄씩 출력하시오.

[개념]
dict 컴프리헨션: {w: len(w) for w in words}
같은 단어가 여러 번 나오면 키가 덮어써져 한 번만 남는다. (고유 키만 출력됨)
사전순 출력: for k in sorted(d): ...

[출력 형식]
각 줄: 단어:길이 (콜론 양옆 공백 없음)

예시:
입력: banana apple apple → 출력:
apple:5
banana:6

입력: kiwi → 출력: kiwi:4

입력: bb a ccc → 출력:
a:1
bb:2
ccc:3
"""

# {단어: 길이} 를 dict 컴프리헨션으로 만든 뒤 사전순으로 출력하세요.
words = input().split()

# dict 컴프리헨션으로 {단어: 글자수} 매핑 만들기
words_dict = {w: len(w) for w in words}
print(words_dict)
# 단어를 오름차순으로 정렬
for key, value in sorted(words_dict.items()):
    print(f"{key}:{value}")