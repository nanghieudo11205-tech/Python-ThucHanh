'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập số lượng khách hàng n và nhập thông tin (tên, tuổi) cho từng khách hàng.
'''

# === PHẦN 1: Nhập từ bàn phím số lượng khách hàng n (n >= 1) ===

while True:
    n = int(input("Number of customers: "))
    if n >= 1:
        break
    print("Giá trị không hợp lệ! Vui lòng nhập số lượng khách hàng n >= 1.")

# === PHẦN 2: Nhập thông tin cho từng khách hàng ===

# range(n): Tạo dãy chỉ số từ 0 đến n - 1 (lặp đúng n lần tương ứng n khách hàng)
for i in range(n):
    # input(...): Nhập tên khách hàng (kiểu chuỗi ký tự str)
    name = input("Customer name: ")
    # int(input(...)): Nhập tuổi khách hàng và ép kiểu sang số nguyên int
    age = int(input("Customer age: "))
    # In thông tin vừa nhập của từng khách hàng để xác nhận
    print(f"Đã nhập: {name}: {age} tuổi")
