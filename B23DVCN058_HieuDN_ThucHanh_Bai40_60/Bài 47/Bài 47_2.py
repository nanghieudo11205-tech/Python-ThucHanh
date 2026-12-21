'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Đọc toàn bộ điểm từ tệp store.txt và lưu vào một danh sách (List).
'''

import os

# === PHẦN 2: Đọc toàn bộ điểm từ tệp store.txt và lưu vào một danh sách (List) ===

# Xác định đường dẫn tuyệt đối đến tệp store.txt cùng thư mục với script
file_path = os.path.join(os.path.dirname(__file__), "store.txt")
# Nếu không tìm thấy theo đường dẫn tuyệt đối thì dự phòng dùng đường dẫn tương đối
if not os.path.exists(file_path):
    file_path = "store.txt"

# Khởi tạo một danh sách rỗng (List) để lưu trữ các điểm số đọc được từ tệp
scores = []

# Mở tệp ở chế độ đọc ("r" - read) với bộ mã UTF-8
with open(file_path, "r", encoding="utf-8") as file:
    # Lặp qua từng dòng văn bản có trong tệp
    for line in file:
        # line.strip(): Loại bỏ khoảng trắng thừa và ký tự xuống dòng '\n' ở đầu và cuối chuỗi
        line = line.strip()
        # Kiểm tra nếu dòng không rỗng (tránh xử lý dòng trống ở cuối tệp)
        if line:
            # float(line): Chuyển đổi dữ liệu chuỗi (str) sang kiểu số thực (float)
            # scores.append(...): Thêm giá trị số thực vừa ép kiểu vào danh sách scores
            scores.append(float(line))

# In danh sách điểm số đã lưu trong List ra màn hình
print("Scores lists: ", scores)
