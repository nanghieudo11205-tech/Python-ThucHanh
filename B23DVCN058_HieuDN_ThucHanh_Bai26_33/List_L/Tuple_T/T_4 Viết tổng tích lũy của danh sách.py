# Bài tập 4: Tính tổng tích lũy của danh sách

numbers = [1, 3]
result = []
current_sum = 0

for x in numbers:
    current_sum += x
    result.append(current_sum)

print("Kết quả:", result)
