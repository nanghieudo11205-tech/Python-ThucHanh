'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập n số nguyên vào List, tìm phần tử lớn nhất và nhỏ nhất trong List.
'''

# === PHẦN 1: Nhập số lượng phần tử n ===

while True:
    n = int(input("Enter n: "))
    if n > 0:
        break
    print("Giá trị không hợp lệ! Vui lòng nhập n > 0.")

# === PHẦN 2: Nhập n số nguyên và lưu vào List ===

numbers = []
for i in range(n):
    num = int(input("Enter number: "))
    numbers.append(num)

# === PHẦN 3: Tìm phần tử lớn nhất và nhỏ nhất trong List ===

# Gán giá trị phần tử đầu tiên (numbers[0]) làm giá trị lớn nhất và nhỏ nhất tạm thời
max_val = numbers[0]
min_val = numbers[0]

# Duyệt qua các phần tử từ vị trí thứ hai trở đi (numbers[1:])
for x in numbers[1:]:
    # Nếu phần tử x lớn hơn max_val hiện tại thì cập nhật max_val
    if x > max_val:
        max_val = x
    # Nếu phần tử x nhỏ hơn min_val hiện tại thì cập nhật min_val
    if x < min_val:
        min_val = x

# In ra giá trị lớn nhất và nhỏ nhất tìm được
print(f"Maximum: {max_val}")
print(f"Minimum: {min_val}")