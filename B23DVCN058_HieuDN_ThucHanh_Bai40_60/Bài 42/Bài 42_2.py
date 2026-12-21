'''
Name: Đỗ Năng Hiệu
Date: 4/11/2026
Mô tả yêu cầu: Xây dựng hàm factorial(n) nhận tham số n là số nguyên không âm, sử dụng phương pháp đệ quy (Recursion) và câu lệnh return để trả về kết quả tính giai thừa.
'''

# === PHẦN 2: Xây dựng hàm factorial(n) sử dụng đệ quy (Recursion) ===

def factorial(n):
    # Điều kiện dừng đệ quy (Base case)
    if n == 0 or n == 1:
        return 1
    # Gọi đệ quy tính giai thừa và trả về kết quả bằng return
    return n * factorial(n - 1)

# Kiểm thử hàm factorial(n) với giá trị nhập từ bàn phím
n = int(input("Enter n: "))
result = factorial(n)
print(f"Factorial of {n} = {result}")
