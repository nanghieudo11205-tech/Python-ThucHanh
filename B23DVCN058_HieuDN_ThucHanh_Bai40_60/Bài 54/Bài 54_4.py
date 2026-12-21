'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập chuỗi ký tự, đếm và hiển thị số lượng nguyên âm và phụ âm (không phân biệt hoa/thường, bỏ qua ký tự khác).
'''

# === PHẦN 1: Nhập một chuỗi ký tự từ bàn phím ===

print("Input:")
text = input("Enter a string: ")

# === PHẦN 2, 3, 4: Đếm số nguyên âm và phụ âm ===

# Tập hợp các ký tự nguyên âm trong tiếng Anh
vowels = "aeiou"

# Khởi tạo 2 biến đếm cho nguyên âm và phụ âm
vowel_count = 0      # Đếm số nguyên âm
consonant_count = 0  # Đếm số phụ âm

# text.lower(): Chuyển chuỗi về chữ thường để so sánh không phân biệt chữ hoa hay chữ thường
for char in text.lower():
    # char.isalpha(): Chỉ xét các ký tự là chữ cái (tự động bỏ qua khoảng trắng, chữ số, ký tự đặc biệt)
    if char.isalpha():
        # Kiểm tra ký tự thuộc tập nguyên âm "aeiou"
        if char in vowels:
            vowel_count += 1
        # Nếu là chữ cái nhưng không phải nguyên âm thì chính là phụ âm
        else:
            consonant_count += 1

# Hiển thị số lượng nguyên âm và phụ âm theo đúng định dạng mẫu
print()
print("Output:")
print(f"Vowels: {vowel_count}")
print(f"Consonants: {consonant_count}")
