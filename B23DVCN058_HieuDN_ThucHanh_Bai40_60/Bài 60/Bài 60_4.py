'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình đọc lại dữ liệu nhân viên từ tệp employees.txt và hiển thị.
'''

import os

# Xác định đường dẫn tệp employees.txt
file_path = os.path.join(os.path.dirname(__file__), "employees.txt")
if not os.path.exists(file_path):
    file_path = "employees.txt"

# === PHẦN 4: Đọc lại dữ liệu từ tệp employees.txt ===

# Khởi tạo danh sách lưu trữ dữ liệu các nhân viên
employees_list = []

# Mở tệp employees.txt ở chế độ đọc ("r")
with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        line = line.strip()  # Bỏ khoảng trắng thừa và ký tự xuống dòng
        if line:
            # line.split(","): Tách chuỗi theo dấu phẩy thành 2 phần tử tương ứng name và salary
            name, salary = line.split(",")
            # Ép kiểu salary sang số nguyên int và lưu vào danh sách dưới dạng Tuple (name, salary)
            employees_list.append((name, int(salary)))

# In dữ liệu đọc được từ tệp ra màn hình
print("Dữ liệu đọc từ tệp employees.txt:")
for name, salary in employees_list:
    print(f"{name}, {salary}")
