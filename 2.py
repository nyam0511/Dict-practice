"""
재고 dict inventory 가 미리 주어집니다.
품목명을 한 줄로 입력받아 그 품목의 재고 수량을 출력하시오.
재고 목록에 없는 품목이면 0 을 출력합니다.

inventory = {"apple": 5, "banana": 2, "cherry": 7}

[출력]
한 줄: 해당 품목의 재고 수량 (없으면 0)

[개념]
inventory[key] 는 없는 키면 KeyError 로 프로그램이 멈춘다.
inventory.get(key, 0) 은 키가 있으면 값을, 없으면 기본값 0 을 안전하게 돌려준다.

예시:
입력: apple → 출력: 5
입력: mango → 출력: 0 (목록에 없음)
입력: cherry → 출력: 7
"""

# 없는 키도 안전하게 다루려면 .get(키, 기본값) 을 쓰세요.
inventory = {"apple": 5, "banana": 2, "cherry": 7}
item = input()

# item이 inventory에 몇 개 있는지 출력(없으면 0)
print(inventory.get(item, 0))