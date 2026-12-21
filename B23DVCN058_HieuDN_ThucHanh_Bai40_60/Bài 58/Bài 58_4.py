'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập thông tin sinh viên, lưu mỗi sinh viên vào một Tuple (name, score) và lưu các Tuple vào một List.
'''

# === PHẦN 1: Nhập số lượng sinh viên n ===

while True:
    n = int(input("Number of students: "))
    if n >= 1:
        break
    print("Giá trị không hợp lệ! Vui lòng nhập n >= 1.")

# === PHẦN 4: Khởi tạo danh sách (List) lưu các Tuple ===
# Khởi tạo một List rỗng để lưu danh sách các bộ dữ liệu sinh viên
students = []

# === PHẦN 2 + 3: Nhập thông tin, tạo Tuple và lưu vào List ===

for i in range(n):
    name = input("Student name: ")
    score = float(input("Score: "))
    # (name, score): Đóng gói thông tin sinh viên thành một Tuple
    # students.append(...): Thêm Tuple sinh viên này vào List students
    students.append((name, score))

# Hiển thị toàn bộ List chứa các Tuple sinh viên
print("Danh sách các Tuple sinh viên trong List:")
print(students)
