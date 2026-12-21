'''
Name: Đỗ Năng Hiệu
Date: 4/11/2026
Mô tả yêu cầu: Viết chương trình nhập số nguyên không âm n (n >= 0), gọi hàm factorial(n) trong chương trình chính và hiển thị kết quả ra màn hình.
'''

# === PHẦN 2 + 3: Xây dựng hàm factorial(n) tính giai thừa bằng đệ quy ===

def factorial(n):
    # Trường hợp cơ sở: factorial(0) = 1, factorial(1) = 1
    if n == 0 or n == 1:
        return 1
    # Bước đệ quy: factorial(n) = n * factorial(n - 1) với n >= 2
    return n * factorial(n - 1)

# === PHẦN 1 + 4: Chương trình chính - Nhập liệu, gọi hàm và hiển thị kết quả ===

# 1. Nhập từ bàn phím một số nguyên không âm n (n >= 0)
while True:
    n = int(input("Enter n: "))
    if n >= 0:
        break
    print("Giá trị không hợp lệ! Vui lòng nhập số nguyên không âm (n >= 0).")

# 4. Gọi hàm factorial(n) trong chương trình chính
result = factorial(n)

# Hiển thị kết quả ra màn hình theo đúng định dạng mẫu
print(f"Factorial of {n} = {result}")
