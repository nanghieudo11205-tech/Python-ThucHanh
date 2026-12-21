'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Đọc tệp store.txt, hiển thị tất cả điểm số, đếm tổng số điểm thuộc từng nhóm và hiển thị kết quả.
'''

import os

# === PHẦN 2: Đọc toàn bộ điểm từ tệp store.txt và lưu vào danh sách (List) ===

file_path = os.path.join(os.path.dirname(__file__), "store.txt")
if not os.path.exists(file_path):
    file_path = "store.txt"

# Khởi tạo danh sách lưu điểm
scores = []

# Mở tệp ở chế độ đọc với mã hoá utf-8
with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        line = line.strip()  # Loại bỏ ký tự khoảng trắng thừa và ký tự xuống dòng
        if line:
            scores.append(float(line))  # Ép kiểu chuỗi sang số thực float rồi thêm vào List

# === PHẦN 3: Hiển thị tất cả điểm số ra màn hình theo đúng thứ tự xuất hiện ===

print("Scores:")
# Duyệt và in lần lượt từng điểm số theo thứ tự trong file
for score in scores:
    print(score)

# === PHẦN 4 & 5: Phân loại, đếm tổng số điểm thuộc từng nhóm và hiển thị kết quả ===

# Khởi tạo 3 biến đếm số lượng sinh viên cho 3 nhóm điểm
excellent_count = 0  # Đếm số điểm >= 8
pass_count = 0       # Đếm số điểm trong khoảng [5, 8)
fail_count = 0       # Đếm số điểm < 5

# Duyệt qua từng điểm trong danh sách để kiểm tra và tăng biến đếm tương ứng
for score in scores:
    if score >= 8:
        # Nếu điểm >= 8 thì tăng biến đếm nhóm Xuất sắc
        excellent_count += 1
    elif score >= 5:
        # Nếu 5 <= điểm < 8 thì tăng biến đếm nhóm Đạt
        pass_count += 1
    else:
        # Các trường hợp còn lại (điểm < 5) tăng biến đếm nhóm Trượt
        fail_count += 1

# Hiển thị bảng tổng kết số lượng theo từng nhóm phân loại
print("Result:")
print(f"Excellent: {excellent_count}")
print(f"Pass: {pass_count}")
print(f"Fail: {fail_count}")
