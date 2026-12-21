'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập thông tin nhân viên và ghi vào tệp employees.txt theo định dạng Name,Salary.
'''

import os

# === PHẦN 1: Nhập số lượng nhân viên n ===

while True:
    n = int(input("Number of employees: "))
    if n >= 1:
        break
    print("Giá trị không hợp lệ! Vui lòng nhập n >= 1.")

# os.path.join: Xác định đường dẫn an toàn đến tệp employees.txt cùng thư mục chương trình
file_path = os.path.join(os.path.dirname(__file__), "employees.txt")

# === PHẦN 2 + 3: Nhập thông tin và ghi vào tệp employees.txt ===

# Mở tệp ở chế độ ghi ("w" - write) với bộ mã UTF-8
# Context Manager 'with open' tự động quản lý và đóng tệp khi hoàn tất
with open(file_path, "w", encoding="utf-8") as file:
    for i in range(n):
        name = input("Employee name: ")
        salary = int(input("Salary: "))
        # Ghi thông tin nhân viên theo đúng định dạng yêu cầu Name,Salary kèm ký tự xuống dòng '\n'
        file.write(f"{name},{salary}\n")

# In thông báo xác nhận đã ghi thành công vào file
print(f"Đã ghi thành công thông tin {n} nhân viên vào tệp employees.txt.")
