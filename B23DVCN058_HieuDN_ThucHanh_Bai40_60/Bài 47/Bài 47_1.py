'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Tạo một tệp văn bản có tên store.txt, chứa danh sách điểm của sinh viên. Mỗi dòng trong tệp lưu một điểm số thực.
'''

import os

# === PHẦN 1: Tạo tệp văn bản store.txt lưu danh sách điểm sinh viên ===

# os.path.dirname(__file__): Lấy đường dẫn thư mục chứa file mã nguồn hiện tại
# os.path.join: Kết hợp đường dẫn an toàn để xác định vị trí tệp store.txt cùng thư mục
file_path = os.path.join(os.path.dirname(__file__), "store.txt")

# Khởi tạo danh sách (List) các điểm số mẫu kiểu số thực (float) của sinh viên
sample_scores = [8.5, 6.0, 4.5, 9.2]

# Mở tệp ở chế độ ghi ("w" - write): tạo mới tệp hoặc ghi đè nếu tệp đã tồn tại
# with open: Quản lý ngữ cảnh (Context Manager), tự động đóng tệp an toàn khi hoàn tất
with open(file_path, "w", encoding="utf-8") as file:
    # Duyệt qua từng giá trị điểm trong danh sách mẫu
    for score in sample_scores:
        # Ghi từng điểm số ra tệp, thêm ký tự xuống dòng '\n' để mỗi điểm nằm trên một dòng riêng
        file.write(f"{score}\n")

# In thông báo tiêu đề ra màn hình
print("Nội dung tệp store.txt:")
# Duyệt qua danh sách để in kiểm tra lại các giá trị điểm đã được ghi
for score in sample_scores:
    print(score)
