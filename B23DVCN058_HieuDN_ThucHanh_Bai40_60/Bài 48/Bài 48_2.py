'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết một hàm xử lý chuỗi: tách các từ, đếm số từ, lưu mỗi từ và độ dài vào tuple (word, length) trong một danh sách và trả về kết quả.
'''

# === PHẦN 2: Xây dựng hàm xử lý chuỗi ===

def process_sentence(text):
    """
    Hàm xử lý chuỗi:
    - Nhận vào chuỗi text
    - Tách thành các từ riêng biệt
    - Đếm tổng số từ
    - Tạo các Tuple dạng (word, length) và thêm vào danh sách List
    - Trả về danh sách các Tuple
    """
    # text.split(): Tách chuỗi thành một danh sách các từ phân tách bởi khoảng trắng (space/tab)
    words = text.split()
    
    # len(words): Đếm tổng số lượng phần tử (từ) có trong danh sách words
    total_words = len(words)
    print(f"Tổng số từ trong chuỗi: {total_words}")
    
    # Khởi tạo danh sách rỗng để chứa các Tuple kết quả
    tuple_list = []
    
    # Duyệt qua từng từ trong danh sách words
    for word in words:
        # len(word): Lấy số lượng ký tự của từ hiện tại
        # (word, len(word)): Tạo một Tuple chứa 2 giá trị là từ và độ dài
        # tuple_list.append(...): Thêm Tuple này vào danh sách
        tuple_list.append((word, len(word)))
        
    # Trả về danh sách chứa các Tuple sau khi xử lý xong
    return tuple_list

# Nhập chuỗi từ bàn phím để chạy thử nghiệm hàm
text = input("Enter a sentence: ")
# Gọi hàm process_sentence với đối số text và gán kết quả trả về cho biến result
result = process_sentence(text)
# In danh sách các Tuple kết quả ra màn hình
print(f"Danh sách các Tuple: {result}")
