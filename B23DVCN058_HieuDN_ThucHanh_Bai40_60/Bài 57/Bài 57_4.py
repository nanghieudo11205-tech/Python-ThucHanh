'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập n số nguyên vào List, tìm phần tử lớn nhất, nhỏ nhất và hiển thị danh sách cùng kết quả.
'''

# === PHẦN 1: Nhập số lượng phần tử n (n > 0) ===

print("Input:")
while True:
    n = int(input("Enter n: "))
    if n > 0:
        break
    print("Giá trị không hợp lệ! Vui lòng nhập n > 0.")

# === PHẦN 2: Nhập n số nguyên và lưu vào một List ===

# Khởi tạo danh sách rỗng để chứa n số nguyên
numbers = []
for i in range(n):
    num = int(input("Enter number: "))
    # Thêm số nguyên vừa nhập vào cuối danh sách
    numbers.append(num)

# === PHẦN 3: Tìm phần tử lớn nhất và nhỏ nhất ===

# max(numbers): Hàm tích hợp của Python tìm giá trị lớn nhất trong danh sách
max_val = max(numbers)
# min(numbers): Hàm tích hợp của Python tìm giá trị nhỏ nhất trong danh sách
min_val = min(numbers)

# === PHẦN 4: Hiển thị danh sách và kết quả theo đúng định dạng mẫu ===

print("Output:")
print(f"List: {numbers}")
print(f"Maximum: {max_val}")
print(f"Minimum: {min_val}")
