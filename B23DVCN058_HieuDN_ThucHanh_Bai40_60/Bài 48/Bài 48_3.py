'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập chuỗi, gọi hàm xử lý chuỗi và hiển thị danh sách các Tuple theo đúng thứ tự xuất hiện của các từ.
'''

# === Xây dựng hàm xử lý chuỗi ===

def process_sentence(text):
    """
    Hàm xử lý chuỗi:
    - Nhận vào chuỗi text
    - Tách chuỗi thành các từ dựa trên khoảng trắng
    - Lưu mỗi từ và độ dài vào một Tuple (word, length)
    - Trả về danh sách chứa các Tuple
    """
    # Tách chuỗi thành danh sách các từ
    words = text.split()
    
    # Khởi tạo danh sách rỗng để lưu các Tuple
    tuple_list = []
    
    # Lặp qua từng từ để tính độ dài và tạo Tuple tương ứng
    for word in words:
        # Tạo Tuple (từ, độ dài) và đưa vào danh sách
        tuple_list.append((word, len(word)))
        
    # Trả về danh sách các Tuple
    return tuple_list


# 1. Nhập từ bàn phím một chuỗi ký tự (một câu gồm nhiều từ)
text = input("Enter a sentence: ")

# 3. Gọi hàm xử lý chuỗi trong chương trình chính và nhận danh sách kết quả
result = process_sentence(text)

# Hiển thị tiêu đề kết quả
print("Output:")
# In danh sách các Tuple theo đúng định dạng mẫu yêu cầu
print(result) 

