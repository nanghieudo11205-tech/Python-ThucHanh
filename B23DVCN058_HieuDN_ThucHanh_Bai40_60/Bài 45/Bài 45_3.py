'''
Name: Đỗ Năng Hiệu
Date: 4/11/2026
Mô tả yêu cầu: Viết chương trình nhập chuỗi ký tự text, đếm và hiển thị tổng số ký tự chữ hoa và chữ thường ra màn hình theo đúng định dạng.
'''

# === PHẦN 1: Nhập từ bàn phím một chuỗi ký tự text ===
text = input("Enter a string: ")

# === PHẦN 2: Duyệt qua từng ký tự trong chuỗi để đếm ===
upper_count = 0  # Biến lưu tổng số ký tự chữ hoa
lower_count = 0  # Biến lưu tổng số ký tự chữ thường

# Duyệt từng ký tự trong chuỗi text
for char in text:
    # Đếm tổng số ký tự chữ hoa (A-Z)
    if char.isupper():
        upper_count += 1
    # Đếm tổng số ký tự chữ thường (a-z)
    elif char.islower():
        lower_count += 1
    # Không tính các ký tự số, khoảng trắng và ký tự đặc biệt

# === PHẦN 3: Hiển thị tổng số ký tự chữ hoa và chữ thường ra màn hình ===
print(f"Number of uppercase letters: {upper_count}")
print(f"Number of lowercase letters: {lower_count}")
