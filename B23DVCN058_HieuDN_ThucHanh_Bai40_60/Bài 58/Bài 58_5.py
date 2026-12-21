'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình quản lý thông tin sinh viên bằng List các Tuple (name, score) và hiển thị danh sách sinh viên theo thực tế nhập.
'''

# === PHẦN 1: Nhập từ bàn phím số lượng sinh viên n (n >= 1) ===
print("Input:")
while True:
    n = int(input("Number of students: "))
    if n >= 1:
        break
    print("Giá trị không hợp lệ! Vui lòng nhập n >= 1.")

# === PHẦN 4: Khởi tạo List lưu các Tuple sinh viên ===
# Khởi tạo List rỗng để chứa tập hợp các Tuple (name, score)
students = []

# === PHẦN 2 + 3: Nhập thông tin, tạo Tuple (name, score) và lưu vào List ===

for i in range(n):
    # Nhập tên sinh viên (chuỗi str)
    name = input("Student name: ")
    # Nhập điểm số sinh viên (số thực float)
    score = float(input("Score: "))
    # Tạo Tuple (name, score) và thêm vào danh sách students
    students.append((name, score))

# === PHẦN 5: Hiển thị danh sách sinh viên theo đúng thực tế nhập ===

print("Output:")
# In trực tiếp danh sách các Tuple theo đúng cấu trúc đầu ra mẫu của đề bài
print(students)
