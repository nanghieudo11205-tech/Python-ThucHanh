'''
Name: Đỗ Năng Hiệu
Date: 6/11/2026
Mô tả yêu cầu: Viết chương trình nhập từ bàn phím một chuỗi ký tự text, tìm từ có độ dài lớn nhất và hiển thị kết quả ra màn hình.
'''

# === PHẦN 1: Nhập từ bàn phím một chuỗi ký tự text ===
text = input("Enter a sentence: ")

# === PHẦN 2: Phân tích chuỗi và tìm từ dài nhất ===
# Tách chuỗi thành các từ riêng biệt dựa trên khoảng trắng
words = text.split()

longest_word = ""
max_length = 0

# Tìm từ có độ dài lớn nhất trong chuỗi
for word in words:
    # Nếu có nhiều từ cùng độ dài lớn nhất, chỉ hiển thị từ xuất hiện đầu tiên (dùng dấu >)
    if len(word) > max_length:
        max_length = len(word)
        longest_word = word

# === PHẦN 3: Hiển thị từ dài nhất và số ký tự của từ đó ra màn hình ===
print(f"Longest word: {longest_word}")
print(f"Length: {max_length}")
