'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập thông tin nhân viên, ghi vào tệp employees.txt, sau đó đọc lại dữ liệu, hiển thị danh sách và đếm số nhân viên có lương từ 10000 trở lên.
'''

import os
import sys

# Đảm bảo in tiếng Việt trên console Windows không bị lỗi font encoding
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

# === PHẦN 1: Nhập số lượng nhân viên n (n >= 1) ===
print("Input:")

while True:
    n = int(input("Number of employees: "))
    if n >= 1:
        break
    print("Giá trị không hợp lệ! Vui lòng nhập n >= 1.")

# os.path.join: Xác định đường dẫn tệp employees.txt cùng thư mục chương trình
file_path = os.path.join(os.path.dirname(__file__), "employees.txt")

# === PHẦN 2 + 3: Nhập thông tin và ghi vào tệp employees.txt (định dạng Name,Salary) ===

# Mở tệp ở chế độ ghi ("w") để ghi dữ liệu mới
with open(file_path, "w", encoding="utf-8") as file:
    for i in range(n):
        name = input("Employee name: ")
        salary = int(input("Salary: "))
        # Ghi từng nhân viên theo cấu trúc Name,Salary trên một dòng
        file.write(f"{name},{salary}\n")

# === PHẦN 4: Đọc lại dữ liệu từ tệp employees.txt ===

employees = []
# Mở tệp ở chế độ đọc ("r") để nạp lại dữ liệu
with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        line = line.strip()
        if line:
            # line.split(","): Tách chuỗi theo dấu phẩy thành tên và lương
            name, salary = line.split(",")
            # Lưu mỗi nhân viên vào List dưới dạng Tuple (name, salary)
            employees.append((name, int(salary)))

# === PHẦN 5: Hiển thị danh sách nhân viên và đếm số nhân viên có lương >= 10000 ===

# Khởi tạo biến đếm số lượng nhân viên có mức lương cao
count_high_salary = 0
print("Output:")
print("\nEmployee List:")
# Duyệt qua từng nhân viên đã đọc từ file
for name, salary in employees:
    # In thông tin nhân viên theo định dạng Name: Salary
    print(f"{name}: {salary}")
    # Kiểm tra điều kiện lương từ 10000 trở lên
    if salary >= 10000:
        count_high_salary += 1  # Tăng biến đếm

# In kết quả tổng số nhân viên có lương >= 10000 ra màn hình
print(f"Employees with salary >= 10000: {count_high_salary}")
