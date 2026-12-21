'''
Name: Đỗ Năng Hiệu
Date: 3/11/2026
Mô tả yêu cầu: Viết chương trình nhập vào 3 số thực num1, num2, num3. Gọi hàm total() và hiển thị kết quả.
'''

# === PHẦN 2: Xây dựng hàm total() ===

# Định nghĩa hàm total nhận 3 tham số kiểu số thực
# Hàm tính tổng và dùng return trả kết quả về cho nơi gọi
def total(num1, num2, num3):
    return num1 + num2 + num3  # Cộng 3 số rồi trả về kết quả

# === PHẦN 1 + 3: Chương trình chính - nhập liệu, gọi hàm, hiển thị ===

# float(input(...)) nhập chuỗi rồi chuyển thành số thực
num1 = float(input("Enter num1: "))  # Nhập số thực thứ nhất
num2 = float(input("Enter num2: "))  # Nhập số thực thứ hai
num3 = float(input("Enter num3: "))  # Nhập số thực thứ ba

# Gọi hàm total(), truyền 3 số vào, nhận kết quả trả về lưu vào biến result
result = total(num1, num2, num3)

# Hiển thị kết quả ra màn hình đúng định dạng yêu cầu
print(f"Total = {result}")
