'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình xây dựng hàm is_palindrome(text) kiểm tra chuỗi đối xứng.
'''

# === PHẦN 2: Xây dựng hàm is_palindrome(text) ===

def is_palindrome(text):
    """
    Hàm nhận tham số text là chuỗi ký tự.
    Kiểm tra chuỗi có giống nhau khi đọc từ trái sang phải và từ phải sang trái hay không.
    Trả về True nếu là chuỗi đối xứng (Palindrome), ngược lại trả về False.
    """
    # text[::-1]: Sử dụng kỹ thuật slicing với bước nhảy -1 để tạo chuỗi đảo ngược
    # So sánh chuỗi gốc text với chuỗi đảo ngược text[::-1]
    return text == text[::-1]

# Kiểm thử hàm với chuỗi mẫu "madam"
test_str = "madam"
print(f"Kiểm tra '{test_str}': {is_palindrome(test_str)}")
