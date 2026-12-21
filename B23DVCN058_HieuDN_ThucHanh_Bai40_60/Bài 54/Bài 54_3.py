'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập chuỗi ký tự và đếm số phụ âm, không phân biệt hoa thường và bỏ qua khoảng trắng, ký tự đặc biệt.
'''

# === PHẦN 1: Nhập chuỗi ký tự từ bàn phím ===
text = input("Enter a string: ")

# === PHẦN 3 + 4: Đếm số phụ âm ===
# Định nghĩa các nguyên âm
vowels = "aeiou"
# Khởi tạo biến đếm số lượng phụ âm
consonant_count = 0

# Duyệt từng ký tự trong chuỗi sau khi đã chuyển sang chữ thường
for char in text.lower():
    # char.isalpha(): Kiểm tra ký tự có phải là chữ cái hay không (loại bỏ chữ số, dấu câu, khoảng trắng)
    # char not in vowels: Đảm bảo chữ cái này không phải là nguyên âm (chữ cái còn lại chính là phụ âm)
    if char.isalpha() and char not in vowels:
        consonant_count += 1

# In kết quả số lượng phụ âm
print(f"Số phụ âm trong chuỗi: {consonant_count}")
