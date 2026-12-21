'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập số lượng n và nhập n số nguyên lưu vào một List.
'''

# === PHẦN 1: Nhập số lượng phần tử n ===

while True:
    n = int(input("Enter n: "))
    if n > 0:
        break
    print("Giá trị không hợp lệ! Vui lòng nhập n > 0.")

# === PHẦN 2: Nhập n số nguyên và lưu vào List ===

# Khởi tạo danh sách rỗng để chứa các số nguyên
numbers = []

# Duyệt n lần (range(n)) để lần lượt nhập từng số nguyên
for i in range(n):
    # Nhập số nguyên từ bàn phím
    num = int(input("Enter number: "))
    # numbers.append(num): Thêm phần tử num vào cuối danh sách numbers
    numbers.append(num)

# In danh sách các số nguyên đã lưu
print(f"Danh sách các số đã nhập: {numbers}")
