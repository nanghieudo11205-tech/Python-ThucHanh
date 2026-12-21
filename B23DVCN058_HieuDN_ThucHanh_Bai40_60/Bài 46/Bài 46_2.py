'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình phân tích chuỗi: tách thành các từ, xác định độ dài từng từ và tìm từ có độ dài lớn nhất trong chuỗi.
'''

# === PHẦN 1: Nhập chuỗi ký tự text ===
text = input("Enter a sentence: ")

# === PHẦN 2: Phân tích chuỗi và tìm từ dài nhất ===
# Tách chuỗi thành các từ riêng biệt dựa trên khoảng trắng
words = text.split()

longest_word = ""
max_length = 0

# Duyệt qua từng từ để xác định độ dài và tìm từ dài nhất
for word in words:
    current_length = len(word)
    print(f"Từ: '{word}' - Độ dài: {current_length}")
    # Nếu có nhiều từ cùng độ dài lớn nhất, chỉ giữ từ xuất hiện đầu tiên (dùng dấu >)
    if current_length > max_length:
        max_length = current_length
        longest_word = word

print(f"\nLongest word: {longest_word}")
print(f"Length: {max_length}")
