'''
Name: Đỗ Năng Hiệu
Date: 4/11/2026
Mô tả yêu cầu: Viết chương trình duyệt qua từng ký tự trong chuỗi để đếm số ký tự chữ hoa (A-Z) và chữ thường (a-z), bỏ qua các ký tự khác.
'''

# === PHẦN 1: Nhập từ bàn phím chuỗi ký tự text ===
text = input("Enter a string: ")

# === PHẦN 2: Duyệt qua từng ký tự trong chuỗi và thực hiện đếm ===
upper_count = 0  # Biến đếm ký tự chữ hoa
lower_count = 0  # Biến đếm ký tự chữ thường

for char in text:
    # Kiểm tra ký tự chữ hoa (A-Z)
    if char.isupper():
        upper_count += 1
    # Kiểm tra ký tự chữ thường (a-z)
    elif char.islower():
        lower_count += 1
    # Không tính các ký tự số, khoảng trắng và ký tự đặc biệt

# Hiển thị kết quả kiểm thử
print(f"Tổng số ký tự chữ hoa: {upper_count}")
print(f"Tổng số ký tự chữ thường: {lower_count}")
