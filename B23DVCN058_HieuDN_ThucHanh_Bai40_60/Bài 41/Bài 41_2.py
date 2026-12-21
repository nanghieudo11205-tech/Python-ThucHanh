'''
Name: Đỗ Năng Hiệu
Date: 3/11/2026
Mô tả yêu cầu: Viết chương trình nhập vào 3 số thực num1, num2, num3. Xây dựng hàm total() tính tổng và return kết quả.
'''

# === PHẦN 2: Xây dựng hàm total(num1, num2, num3) ===

# Định nghĩa hàm total nhận vào 3 tham số là 3 số thực
def total(num1, num2, num3):
    # Tính tổng 3 số và dùng return trả về kết quả
    return num1 + num2 + num3

# === Phần nhập liệu để kiểm thử hàm ===
num1 = float(input("Enter num1: "))
num2 = float(input("Enter num2: "))
num3 = float(input("Enter num3: "))

# Gọi hàm total() và lưu kết quả vào biến result
result = total(num1, num2, num3)

# In kết quả tổng
print(f"Total = {result}")
