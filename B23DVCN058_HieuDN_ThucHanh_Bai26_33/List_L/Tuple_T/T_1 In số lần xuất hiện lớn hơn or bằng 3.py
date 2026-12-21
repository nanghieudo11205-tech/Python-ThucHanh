# Bài tập 1: In ra các số xuất hiện ít nhất 3 lần

list_numbers = [1, 5, 1, 8, 4, 1, 4, 3, 2, 8, 4, 9]

# Đếm số lần xuất hiện từng phần tử
counts = {}
for x in list_numbers:
    counts[x] = counts.get(x, 0) + 1

# Lọc các số có số lần xuất hiện >= 3
result = [x for x, count in counts.items() if count >= 3]

print("Các số xuất hiện ít nhất 3 lần:", result)
