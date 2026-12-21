'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập chuỗi text, ký tự ch và đếm số lần ký tự ch xuất hiện trong chuỗi.
'''

# === PHẦN 1: Nhập chuỗi ký tự text ===
text = input("Enter a string: ")

# === PHẦN 2: Nhập ký tự cần tìm ch ===
ch = input("Enter a character: ")

# === PHẦN 3: Đếm số lần ký tự ch xuất hiện trong chuỗi ===
# Khởi tạo biến đếm
count = 0

# Duyệt tuần tự qua từng ký tự trong chuỗi text
for char in text:
    # So sánh ký tự hiện tại có trùng khớp chính xác với ký tự ch hay không
    if char == ch:
        # Nếu trùng khớp thì tăng biến đếm lên 1
        count += 1

# Hiển thị số lần xuất hiện
print(f"Số lần xuất hiện của ký tự '{ch}': {count}")
