'''
Name: Đỗ Năng Hiệu
Date: 4/11/2026
Mô tả yêu cầu: Viết chương trình nhập chuỗi ký tự text. Xây dựng hàm count_words(text) tách từ dựa trên khoảng trắng, in mỗi từ trên một dòng và trả về tổng số từ.
'''

# ===Xây dựng hàm count_words(text) ===

def count_words(text):
    """
    Hàm nhận tham số text, tách từ dựa trên khoảng trắng,
    hiển thị các từ trên từng dòng và trả về tổng số từ.
    """
    # Tách chuỗi thành danh sách các từ riêng biệt dựa trên khoảng trắng
    words = text.split()
    
    # Hiển thị tất cả các từ trong chuỗi, mỗi từ trên một dòng
    print("Words in the sentence:")
    for word in words:
        print(word)
    
    # Đếm và trả về tổng số từ bằng câu lệnh return
    return len(words)

# 1. Nhập từ bàn phím một chuỗi ký tự text
text = input("Enter a sentence: ")

# 3. Gọi hàm count_words(text) trong chương trình chính
total = count_words(text)

# Hiển thị tổng số từ ra màn hình
print()
print(f"Total number of words: {total}")
