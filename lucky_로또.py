import random

# 1~45 중에서 중복 없이 6개 뽑기
numbers = random.sample(range(1, 46), 6)

# 오름차순 정렬
numbers.sort()

# 출력
print("로또 번호:", numbers)