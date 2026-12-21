'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Xây dựng hàm is_palindrome(text) kiểm tra chuỗi có giống nhau khi đọc xuôi và ngược hay không, trả về True hoặc False.
'''

# === PHẦN 2 + 3: Xây dựng hàm kiểm tra và trả về True/False ===

def is_palindrome(text):
    """
    Hàm kiểm tra chuỗi text:
    - Đọc từ trái sang phải: text
    - Đọc từ phải sang trái: text[::-1]
    - Trả về True nếu bằng nhau, False nếu khác nhau.
    """
    # Tạo chuỗi đảo ngược bằng cú pháp slicing [::-1]
    reversed_text = text[::-1]
    
    # So sánh chuỗi ban đầu với chuỗi đảo ngược
    if text == reversed_text:
        return True   # Chuỗi đối xứng
    else:
        return False  # Không phải chuỗi đối xứng

# Nhập chuỗi từ bàn phím để kiểm thử
text = input("Enter a string: ")
# Gọi hàm và nhận giá trị boolean (True/False)
result = is_palindrome(text)
# In kết quả trả về của hàm
print(f"Giá trị trả về của hàm is_palindrome('{text}'): {result}")
