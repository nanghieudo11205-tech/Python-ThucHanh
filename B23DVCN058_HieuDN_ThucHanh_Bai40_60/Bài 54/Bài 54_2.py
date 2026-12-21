'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập chuỗi ký tự và đếm số nguyên âm (a, e, i, o, u), không phân biệt hoa thường.
'''

# === PHẦN 1: Nhập chuỗi ký tự từ bàn phím ===
print("Input:")
text = input("Enter a string: ")

# === PHẦN 2 + 4: Đếm số nguyên âm ===
print("Output:")
# Định nghĩa chuỗi chứa 5 nguyên âm tiếng Anh ở dạng chữ thường
vowels = "aeiou"
# Khởi tạo biến đếm số lượng nguyên âm
vowel_count = 0

# text.lower(): Chuyển toàn bộ chuỗi sang chữ thường để đếm không phân biệt hoa/thường
for char in text.lower():
    # char in vowels: Kiểm tra ký tự hiện tại có nằm trong tập nguyên âm hay không
    if char in vowels:
        vowel_count += 1  # Tăng biến đếm nguyên âm thêm 1

# In kết quả số lượng nguyên âm tìm được
print(f"Số nguyên âm trong chuỗi: {vowel_count}")
