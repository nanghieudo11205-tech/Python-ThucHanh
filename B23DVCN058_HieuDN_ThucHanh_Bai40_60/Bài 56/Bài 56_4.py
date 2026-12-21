'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập chuỗi, gọi hàm is_palindrome(text) và hiển thị kết quả chuỗi có phải là palindrome hay không.
'''

# === PHẦN 2 + 3: Xây dựng hàm is_palindrome(text) ===

def is_palindrome(text):
    """
    Kiểm tra chuỗi có đối xứng (đọc xuôi và ngược giống nhau) hay không.
    Trả về True nếu đúng, ngược lại trả về False.
    """
    # So sánh trực tiếp chuỗi text với chuỗi đảo ngược text[::-1]
    return text == text[::-1]

# === PHẦN 1 + 4: Chương trình chính ===

# 1. Nhập một chuỗi ký tự từ bàn phím

print("Input:")
text = input("Enter a string: ")

# 4. Gọi hàm is_palindrome(text) và rẽ nhánh hiển thị kết quả
print("Output:")
if is_palindrome(text):
    # Nếu hàm trả về True, in thông báo là chuỗi palindrome
    print(f"{text} is a palindrome.")
else:
    # Nếu hàm trả về False, in thông báo không phải palindrome
    print(f"{text} is not a palindrome.")
