'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập số lượng nhân viên n và nhập tên cùng mức lương của từng nhân viên.
'''

# === PHẦN 1: Nhập số lượng nhân viên n ===

while True:
    n = int(input("Number of employees: "))
    if n >= 1:
        break
    print("Giá trị không hợp lệ! Vui lòng nhập n >= 1.")

# === PHẦN 2: Nhập tên và mức lương của từng nhân viên ===

# Lặp n lần để nhập thông tin cho n nhân viên
for i in range(n):
    # input(...): Nhập họ tên nhân viên (chuỗi str)
    name = input("Employee name: ")
    # int(input(...)): Nhập mức lương nhân viên và ép kiểu sang số nguyên int
    salary = int(input("Salary: "))
    # In thông tin nhân viên vừa nhập để kiểm tra
    print(f"-> Đã nhập nhân viên: {name}, Lương: {salary}")
