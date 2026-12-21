'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập thông tin sinh viên và lưu thông tin vào một Tuple có dạng (name, score).
'''

# === PHẦN 1: Nhập số lượng sinh viên n ===

while True:
    n = int(input("Number of students: "))
    if n >= 1:
        break
    print("Giá trị không hợp lệ! Vui lòng nhập n >= 1.")

# === PHẦN 2 + 3: Nhập và lưu thông tin vào Tuple dạng (name, score) ===

for i in range(n):
    name = input("Student name: ")
    score = float(input("Score: "))
    # (name, score): Tạo cấu trúc Tuple gồm 2 phần tử tên và điểm của sinh viên
    student_tuple = (name, score)
    # In Tuple vừa tạo ra màn hình
    print(f"Tuple thông tin sinh viên: {student_tuple}")
