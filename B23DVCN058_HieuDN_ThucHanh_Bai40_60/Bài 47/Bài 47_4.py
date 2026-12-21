'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Đọc tệp store.txt và phân loại điểm số thành ba nhóm: Excellent (>= 8), Pass (5 <= Điểm < 8), Fail (< 5).
'''

import os

# === PHẦN 2: Đọc điểm từ tệp store.txt vào List ===

file_path = os.path.join(os.path.dirname(__file__), "store.txt")
if not os.path.exists(file_path):
    file_path = "store.txt"

# Khởi tạo danh sách lưu điểm
scores = []

# Mở và đọc từng dòng trong tệp
with open(file_path, "r", encoding="utf-8") as file:
    for line in file:
        line = line.strip()
        if line:
            scores.append(float(line))  # Chuyển đổi chuỗi thành số thực

# === PHẦN 4: Phân loại từng điểm số thành ba nhóm ===
# - Nhóm Xuất sắc (Excellent): Điểm >= 8
# - Nhóm Đạt (Pass): 5 <= Điểm < 8
# - Nhóm Không đạt (Fail): Điểm < 5

# Duyệt qua từng điểm số trong danh sách đã đọc
for score in scores:
    # Điều kiện 1: Điểm từ 8.0 trở lên xếp loại Excellent
    if score >= 8:
        group = "Excellent"
    # Điều kiện 2: Điểm từ 5.0 đến dưới 8.0 xếp loại Pass
    elif score >= 5:
        group = "Pass"
    # Điều kiện 3: Điểm dưới 5.0 xếp loại Fail
    else:
        group = "Fail"
    
    # In kết quả phân loại của từng điểm ra màn hình
    print(f"Score {score} -> {group}")
