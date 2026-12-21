'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập số lượng sinh viên n và nhập tên, điểm trung bình của từng sinh viên.
'''

# === PHẦN 1: Nhập số lượng sinh viên n ===

while True:
    n = int(input("Number of students: "))
    if n >= 1:
        break
    print("Giá trị không hợp lệ! Vui lòng nhập n >= 1.")

# === PHẦN 2: Nhập tên và điểm trung bình của từng sinh viên ===

# Lặp đúng n lần tương ứng với n sinh viên cần nhập
for i in range(n):
    # input(...): Nhập tên sinh viên dưới dạng chuỗi ký tự str
    name = input("Student name: ")
    # float(input(...)): Nhập điểm trung bình và ép kiểu sang số thực float
    score = float(input("Score: "))
    # In ra thông tin sinh viên vừa nhập để kiểm tra
    print(f"-> Đã nhập sinh viên: {name}, Điểm: {score}")
