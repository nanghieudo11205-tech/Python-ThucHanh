'''
Name: Đỗ Năng Hiệu
Date: 4/11/2026
Mô tả yêu cầu: Xây dựng hàm factorial(n) theo chi tiết công thức tính giai thừa: factorial(0) = 1, factorial(1) = 1, factorial(n) = n * factorial(n - 1) với n >= 2.
'''

# === PHẦN 3: Cài đặt hàm factorial(n) theo công thức giai thừa ===

def factorial(n):
    # factorial(0) = 1
    if n == 0:
        return 1
    # factorial(1) = 1
    elif n == 1:
        return 1
    # factorial(n) = n * factorial(n - 1) với n >= 2
    else:
        return n * factorial(n - 1)

# Kiểm thử hàm với công thức tính giai thừa
n = int(input("Enter n: "))
if n >= 0:
    print(f"Factorial of {n} = {factorial(n)}")
else:
    print("Vui lòng nhập n >= 0.")
