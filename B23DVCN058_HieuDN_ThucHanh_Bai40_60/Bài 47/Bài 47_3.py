'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Đọc tệp store.txt và hiển thị tất cả điểm số ra màn hình theo đúng thứ tự xuất hiện trong tệp.
'''

import os

# === PHẦN 2: Đọc điểm từ tệp store.txt vào List ===

# Xác định đường dẫn file store.txt cùng thư mục
file_path = os.path.join(os.path.dirname(__file__), "store.txt")
if not os.path.exists(file_path):
    file_path = "store.txt"

# Khởi tạo danh sách lưu trữ điểm số
scores = []

# Mở file store.txt ở chế độ đọc
with open(file_path, "r", encoding="utf-8") as file:
    # Đọc tuần tự từng dòng trong file
    for line in file:
        line = line.strip()  # Cắt bỏ ký tự xuống dòng và khoảng trắng thừa
        if line:
            scores.append(float(line))  # Ép kiểu sang số thực float và nạp vào danh sách

# === PHẦN 3: Hiển thị tất cả điểm số ra màn hình theo đúng thứ tự xuất hiện ===

print("Scores:")
# Duyệt tuần tự qua từng phần tử trong danh sách scores
for score in scores:
    # In từng điểm số ra màn hình theo đúng thứ tự xuất hiện ban đầu
    print(score)
